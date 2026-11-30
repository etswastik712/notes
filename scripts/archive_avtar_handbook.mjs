#!/usr/bin/env node
// Archive the public Mathematical Methods Handbook using its own paginated print view.
// Requires Node.js 20+, a Chromium-family browser, and Poppler's pdfinfo.
import { spawn, execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, mkdtempSync, readFileSync, renameSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { parseArgs } from 'node:util';
import { fileURLToPath } from 'node:url';

const home = 'https://avtarfr.github.io/mmp-handbook/';
const root = fileURLToPath(new URL('../physics/mathematical-physics/books/avtar-mathematical-methods/', import.meta.url));
const contentsPath = join(root, 'catalog.json');
const manifestPath = join(root, 'manifest.json');
const indexPath = join(root, 'Avtar Mathematical Methods Index.md');
const layers = 'proofs,examples,applications';
const { values: options } = parseArgs({ options: {
  browser: { type: 'string' },
  catalog: { type: 'string' },
  chapter: { type: 'string', multiple: true, default: [] },
  refresh: { type: 'boolean' },
  help: { type: 'boolean' },
} });

if (options.help) {
  console.log('node scripts/archive_avtar_handbook.mjs [--browser PATH] [--catalog FILE] [--chapter part/chapter] [--refresh]');
  console.log('Archives all chapters by default. A verified local PDF is reused. Repeat --chapter for a subset.');
  process.exit(0);
}

const readJson = path => JSON.parse(readFileSync(path, 'utf8'));
const digest = data => createHash('sha256').update(data).digest('hex');

function atomicWrite(path, data) {
  mkdirSync(dirname(path), { recursive: true });
  const temporary = path + '.partial-' + process.pid;
  try {
    writeFileSync(temporary, data);
    renameSync(temporary, path);
  } finally {
    rmSync(temporary, { force: true });
  }
}

async function catalogue() {
  if (options.catalog) return readJson(options.catalog);
  if (!options.refresh && existsSync(contentsPath)) return readJson(contentsPath);
  const response = await fetch(new URL('data/catalog.json', home), { signal: AbortSignal.timeout(30_000) });
  if (!response.ok) throw Error('Catalogue HTTP ' + response.status);
  return response.json();
}

const safeSlug = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const safeId = /^[a-z0-9-]+\.[a-z0-9-]+$/;
const folderSlug = value => value.toLowerCase().replaceAll(/[^a-z0-9]+/g, '-').replaceAll(/^-|-$/g, '');

function chapterJobs(data) {
  if (!data.generated || !Array.isArray(data.chapters) || !Array.isArray(data.units) || !data.units.length) {
    throw Error('Invalid catalogue');
  }
  const byChapter = new Map();
  const ids = new Set();
  for (const unit of [...data.units].sort((a, b) => a.order - b.order)) {
    if (!safeId.test(unit.id) || ids.has(unit.id)) throw Error('Invalid or duplicate unit ' + unit.id);
    ids.add(unit.id);
    const key = unit.part + '/' + unit.chapter;
    if (!byChapter.has(key)) byChapter.set(key, []);
    byChapter.get(key).push(unit);
  }
  const jobs = data.chapters.map(meta => {
    if (!safeSlug.test(meta.part) || !safeSlug.test(meta.chapter) || !meta.title) throw Error('Invalid chapter in catalogue');
    const key = meta.part + '/' + meta.chapter;
    const units = byChapter.get(key);
    if (!units?.length) throw Error('No units for ' + key);
    byChapter.delete(key);
    const folder = folderSlug(units[0].partTitle);
    if (!safeSlug.test(folder)) throw Error('Invalid topic folder for ' + key);
    const print = new URL('print/', home);
    print.search = new URLSearchParams({ u: units.map(x => x.id).join(','), l: layers, t: meta.title });
    return { key, meta, units, folder, pdf: folder + '/' + meta.chapter + '.pdf', print: print.href };
  });
  if (byChapter.size || new Set(jobs.map(x => x.pdf)).size !== jobs.length) throw Error('Unmapped units or duplicate output paths');
  for (const key of options.chapter) {
    if (!jobs.some(job => job.key === key)) throw Error('Unknown chapter ' + key);
  }
  return jobs;
}

function validChapter(job, entry, generation) {
  const path = join(root, job.pdf);
  return entry?.catalogue === generation && entry.pdf === job.pdf &&
    entry.units?.map(unit => unit.id).join() === job.units.map(unit => unit.id).join() &&
    existsSync(path) && entry.sha256 === digest(readFileSync(path));
}

function writeIndex(data, jobs, completed) {
  const lines = ['# Avtar Mathematical Methods Index', '',
    'Local PDF archive of Sumangalam Avtar Sharma’s [Mathematical Methods Handbook](' + home + ').',
    'Each chapter includes the handbook’s proofs, worked examples, exercises, applications, and references.',
    'The handbook text is [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Quoted excerpts retain their original copyright.',
    '', 'Catalogue revision: ' + data.generated + '.', '',
    'Archived chapters: ' + jobs.filter(job => completed[job.key]?.catalogue === data.generated).length + ' / ' + jobs.length + '.',
    'The [manifest](manifest.json) records each unit’s source URL and its physical PDF page.', ''];
  let previous;
  for (const job of jobs) {
    if (previous !== job.folder) {
      if (previous) lines.push('');
      previous = job.folder;
      lines.push('## ' + job.units[0].partTitle, '', '| Chapter | Units | Pages | Online source |', '|---|---:|---:|---|');
    }
    const entry = completed[job.key];
    const saved = entry?.catalogue === data.generated;
    const title = job.meta.title.replaceAll('|', '\\|');
    lines.push('| ' + (saved ? '[' + title + '](' + job.pdf + ')' : title) + ' | ' + job.units.length + ' | ' +
      (saved ? entry.pages : 'Pending') + ' | [Handbook chapter](' + new URL(job.meta.url, home) + ') |');
  }
  atomicWrite(indexPath, lines.join('\n') + '\n');
}

class Chromium {
  constructor(binary, profile) {
    const child = spawn(binary, [
      '--headless', '--disable-gpu', '--disable-dev-shm-usage', '--disable-background-networking',
      '--disable-extensions', '--no-first-run', '--no-default-browser-check', '--remote-debugging-pipe',
      '--user-data-dir=' + profile, 'about:blank',
    ], { stdio: ['ignore', 'ignore', 'pipe', 'pipe', 'pipe'] });
    this.child = child;
    this.next = 0;
    this.pending = new Map();
    this.stderr = '';
    child.stderr.on('data', chunk => { this.stderr = (this.stderr + chunk).slice(-2800); });
    child.on('error', err => { this.error = err; this.fail(err); });
    child.stdio[3].on('error', err => { this.error = err; this.fail(err); });
    this.exited = new Promise(resolve => child.once('close', (code, signal) => {
      this.error = Error('Browser exited (' + (signal ?? code) + ')\n' + this.stderr);
      this.fail(this.error);
      resolve();
    }));
    let buffer = '';
    child.stdio[4].setEncoding('utf8');
    child.stdio[4].on('data', chunk => {
      buffer += chunk;
      let end;
      while ((end = buffer.indexOf('\0')) >= 0) {
        const message = JSON.parse(buffer.slice(0, end));
        buffer = buffer.slice(end + 1);
        const pending = this.pending.get(message.id);
        if (!pending) continue;
        clearTimeout(pending.timer);
        this.pending.delete(message.id);
        if (message.error) pending.reject(Error(message.error.message));
        else pending.resolve(message.result);
      }
    });
  }

  fail(err) {
    for (const { reject, timer } of this.pending.values()) {
      clearTimeout(timer);
      reject(err);
    }
    this.pending.clear();
  }

  send(method, params = {}, sessionId) {
    if (this.error) return Promise.reject(this.error);
    const id = ++this.next;
    return new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        this.pending.delete(id);
        reject(Error('Browser timed out in ' + method + '\n' + this.stderr));
      }, 90_000);
      this.pending.set(id, { resolve, reject, timer });
      this.child.stdio[3].write(JSON.stringify({ id, method, params, sessionId }) + '\0');
    });
  }

  async close() {
    const timeout = setTimeout(() => this.child.kill('SIGKILL'), 10_000);
    try {
      if (!this.error) await this.send('Browser.close').catch(() => {});
      else this.child.kill('SIGTERM');
      await this.exited;
    } finally {
      clearTimeout(timeout);
    }
  }
}

async function render(browser, job, generation) {
  const { targetId } = await browser.send('Target.createTarget', { url: 'about:blank' });
  try {
    const { sessionId } = await browser.send('Target.attachToTarget', { targetId, flatten: true });
    const send = (method, args) => browser.send(method, args, sessionId);
    const nav = await send('Page.navigate', { url: job.print });
    if (nav.errorText) throw Error(nav.errorText);
    const expected = job.units.map(unit => 'u-' + unit.id.replaceAll('.', '_'));
    const inspect = '(' + ((ids) => {
      if (location.origin !== 'https://avtarfr.github.io') return null;
      const status = document.querySelector('#print-status')?.textContent || '';
      if (/Could not|Nothing to print/i.test(status)) return { error: status };
      if (!document.body?.dataset.ready || document.fonts.status !== 'loaded') return null;
      const pages = [...document.querySelectorAll('.pagedjs_page')];
      const locations = {};
      pages.forEach((page, i) => {
        for (const node of page.querySelectorAll('[id]')) {
          if (ids.includes(node.id)) locations[node.id] ??= i + 1;
        }
      });
      const badImages = [...document.querySelectorAll('.pagedjs_page img')].filter(img => !img.complete || !img.naturalWidth);
      if (badImages.some(img => !img.complete)) return null;
      return { pages: pages.length, locations, badImages: badImages.map(img => img.src) };
    }).toString() + ')(' + JSON.stringify(expected) + ')';
    let result;
    const deadline = Date.now() + 85_000;
    while (!result && Date.now() < deadline) {
      const value = await send('Runtime.evaluate', { expression: inspect, returnByValue: true });
      if (value.exceptionDetails) throw Error(value.exceptionDetails.exception?.description || 'Print page inspection failed');
      result = value.result.value;
      if (!result) await new Promise(resolve => setTimeout(resolve, 250));
    }
    if (!result || result.error) throw Error(result?.error || 'Print view did not finish');
    if (result.badImages.length) throw Error('Images missing from print view: ' + result.badImages.join(', '));
    if (expected.some(id => !result.locations[id])) throw Error('One or more requested units absent from print view');
    const { data } = await send('Page.printToPDF', {
      preferCSSPageSize: true, printBackground: true, displayHeaderFooter: false,
    });
    const pdf = Buffer.from(data, 'base64');
    const info = execFileSync('pdfinfo', ['-'], { input: pdf, encoding: 'utf8' });
    const pages = Number(info.match(/^Pages:\s+(\d+)/m)?.[1]);
    if (pages !== result.pages) throw Error('PDF page count ' + pages + ' differs from print view ' + result.pages);
    const bookmarks = execFileSync('pdfinfo', ['-dests', '-'], { input: pdf, encoding: 'utf8' });
    const unitPages = new Map([...bookmarks.matchAll(/^\s*(\d+)\s+\[[^\]]+\]\s+"(u-[a-z0-9_-]+)"$/gm)]
      .map(([, page, id]) => [id, Number(page)]));
    if (unitPages.size !== expected.length || expected.some(id => unitPages.get(id) !== result.locations[id])) {
      throw Error('PDF unit destinations do not match the print view');
    }
    atomicWrite(join(root, job.pdf), pdf);
    return {
      catalogue: generation, pdf: job.pdf, pages, sha256: digest(pdf),
      title: job.meta.title, topic: job.units[0].partTitle,
      source: new URL(job.meta.url, home).href, print: job.print,
      units: job.units.map((unit, i) => ({
        id: unit.id, title: unit.title, level: unit.level, page: result.locations[expected[i]],
        source: new URL(unit.url, home).href, prerequisites: unit.prereqs,
      })),
    };
  } finally {
    await browser.send('Target.closeTarget', { targetId }).catch(() => {});
  }
}

async function main() {
  const data = await catalogue();
  const jobs = chapterJobs(data);
  const completed = existsSync(manifestPath) ? readJson(manifestPath).chapters : {};
  const requested = jobs.filter(job => !options.chapter.length || options.chapter.includes(job.key));
  const pending = requested.filter(job => !validChapter(job, completed[job.key], data.generated));
  for (const job of pending) delete completed[job.key];
  atomicWrite(contentsPath, JSON.stringify(data, null, 2) + '\n');
  function checkpoint() {
    atomicWrite(manifestPath, JSON.stringify({ source: home, author: 'Sumangalam Avtar Sharma', catalogue: data.generated, chapters: completed }, null, 2) + '\n');
    writeIndex(data, jobs, completed);
  }
  checkpoint();
  console.log('Selected ' + requested.length + ' chapters. Reusing ' + (requested.length - pending.length) + ', exporting ' + pending.length + '.');
  if (!pending.length) return;

  const executable = options.browser || process.env.MMP_BROWSER ||
    ['/usr/bin/chromium', '/usr/bin/google-chrome', '/opt/brave-bin/brave'].find(existsSync) || 'chromium';
  const profile = mkdtempSync(join(tmpdir(), 'mmp-archive-browser-'));
  const browser = new Chromium(executable, profile);
  let failures = 0;
  try {
    for (const job of pending) {
      try {
        try {
          completed[job.key] = await render(browser, job, data.generated);
        } catch (err) {
          if (browser.error) throw err;
          console.warn('Retrying ' + job.key + ': ' + err.message);
          completed[job.key] = await render(browser, job, data.generated);
        }
        checkpoint();
        console.log('Saved ' + job.pdf + ' (' + job.units.length + ' units, ' + completed[job.key].pages + ' pages)');
      } catch (err) {
        console.error('Failed ' + job.key + ': ' + err.message);
        failures++;
        if (browser.error) break;
      }
    }
  } finally {
    await browser.close();
    rmSync(profile, { recursive: true, force: true });
  }
  if (failures) process.exitCode = 1;
}

main().catch(error => { console.error(error.message); process.exitCode = 1; });
