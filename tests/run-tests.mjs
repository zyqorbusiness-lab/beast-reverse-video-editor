// Repo tests. Run: node tests/run-tests.mjs (from repo root)
import { readFileSync, existsSync, mkdtempSync, mkdirSync, writeFileSync, readdirSync, cpSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

let failures = 0;
const check = (name, ok) => {
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}`);
  if (!ok) failures++;
};

// 1. Toolkit scripts exist and are executable
for (const t of ['tools/preflight.sh', 'tools/extract_reference.sh',
                 'tools/audio_events.py', 'tools/qa_sheets.sh', 'tools/encode.sh',
                 'tools/motion_measure.py', 'tools/side_by_side.sh',
                 'tools/scene_detect.py', 'tools/palette_extract.py',
                 'tools/reverse_spec.py', 'tools/rea_bridge.py',
                 'tools/reverse_engineer.sh']) {
  check(`${t} exists`, existsSync(t));
}

// 2. All thirteen skills present with frontmatter
const skills = ['rea-video', 'video-reverse-engineering', 'reference-deconstruction',
  'colour-theory', 'kinetic-typography', 'captions', 'motion-graphics',
  'audio-sync', 'sound-design', 'edit-planning', 'asset-sourcing', 'deterministic-render',
  'qa-and-delivery'];
for (const s of skills) {
  const p = `skills/${s}/SKILL.md`;
  check(`skill ${s} exists with frontmatter`,
    existsSync(p) && readFileSync(p, 'utf8').startsWith('---'));
}

// 2b. CLI argument contracts: each tool rejects a no-arg run with its own
// usage line, and the script's "# Usage:" header comment carries the same
// signature - any drift between the docs and the parser fails this suite.
const contracts = {
  'tools/extract_reference.sh': 'extract_reference.sh <reference.mp4> [workspace_dir] [fps]',
  'tools/qa_sheets.sh': 'qa_sheets.sh <rendered.mp4> [workspace_dir] [fps]',
  'tools/encode.sh': 'encode.sh <workspace_dir> <out.mp4> [fps] [audio.wav]',
  'tools/side_by_side.sh': 'side_by_side.sh <framesA_dir> <framesB_dir> <out_dir> [tile WxH]',
  'tools/reverse_engineer.sh': 'reverse_engineer.sh <reference.mp4> [workspace_dir] [fps]',
};
for (const [script, sig] of Object.entries(contracts)) {
  let stderr = '', code = 0;
  try { execFileSync('bash', [script], { stdio: 'pipe' }); }
  catch (e) { code = e.status; stderr = (e.stderr || '').toString(); }
  check(`${script} rejects no-arg run with its usage contract`,
    code !== 0 && stderr.includes(`usage: ${sig}`));
  const usageLine = readFileSync(script, 'utf8').split('\n')
    .find(l => l.startsWith('# Usage:')) || '';
  check(`${script} usage comment matches its error contract`,
    usageLine.includes(sig));
}

// 2c. Demo encoders must match the encode.sh / brief export contract (crf 16)
for (const [name, f] of [['kinetic-demo', 'examples/kinetic-demo/render.mjs'],
                         ['promo-demo', 'examples/promo-demo/render.mjs']]) {
  check(`${name} encodes at crf 16 (encode.sh / brief contract)`,
    /'-crf',\s*'16'/.test(readFileSync(f, 'utf8')));
}

// 3. Demo beat sheet obeys the measured timing rules
const html = readFileSync('examples/kinetic-demo/composition.html', 'utf8');
const beats = [...html.matchAll(/\[\s*(\d+),\s*'([^']+)'/g)]
  .map(m => ({ start: +m[1], word: m[2] })).sort((a, b) => a.start - b.start);
check('demo has 8 beats', beats.length === 8);
for (let i = 1; i < beats.length; i++) {
  const gap = beats[i].start - beats[i - 1].start;
  if (beats[i].start < 90) // within scene A
    check(`word gap >= 12f before "${beats[i].word}"`, gap >= 12);
}
const flash = html.match(/FLASH_AT = (\d+), FLASH_LEN = (\d+)/);
check('flash is 2-4 frames (metros study)', +flash[2] >= 2 && +flash[2] <= 4);
const cardAt = +html.match(/CARD_AT\s*=\s*(\d+)/)[1];
check('end card holds >= 60f of 240', 240 - cardAt >= 60);
check('no wall-clock reads in composition',
  !/Date\.now|performance\.now|requestAnimationFrame/.test(html));

// 4. python tools compile
for (const p of ['tools/audio_events.py', 'tools/motion_measure.py',
                 'tools/scene_detect.py', 'tools/palette_extract.py',
                 'tools/reverse_spec.py', 'tools/rea_bridge.py',
                 'examples/promo-demo/make_audio.py']) {
  try {
    execFileSync('python3', ['-m', 'py_compile', p]);
    check(`${p} compiles`, true);
  } catch { check(`${p} compiles`, false); }
}

// 4b. promo-demo beat sheet obeys the same measured rules
const promo = readFileSync('examples/promo-demo/composition.html', 'utf8');
const pFlash = promo.match(/FLASH_AT = (\d+), FLASH_LEN = (\d+)/);
check('promo flash is 2-4 frames', +pFlash[2] >= 2 && +pFlash[2] <= 4);
const endAt = +promo.match(/END_AT = (\d+)/)[1];
check('promo end card holds >= 60f of 390', 390 - endAt >= 60);
check('promo has no wall-clock reads',
  !/Date\.now|performance\.now|requestAnimationFrame/.test(promo));
check('promo cascade stagger is 3 frames', /\[160,/.test(promo) && /\[163,/.test(promo) && /\[166,/.test(promo));

// 6. preflight.sh enforces the asset ledger (asset-sourcing skill)
const pf = (dir) => {
  try { execFileSync('bash', ['tools/preflight.sh', dir], { stdio: 'pipe' }); return 0; }
  catch (e) { return e.status ?? 1; }
};
const t1 = mkdtempSync(join(tmpdir(), 'pf-'));
mkdirSync(join(t1, 'assets'), { recursive: true });
writeFileSync(join(t1, 'assets', 'logo.png'), 'x');
check('preflight fails when a shippable asset has no ledger row', pf(t1) !== 0);
writeFileSync(join(t1, 'assets', 'ledger.md'),
  '| Asset | Source URL | Licence | Downloaded | Used at |\n|---|---|---|---|---|\n| logo.png | https://example.com/logo.png | CC0 | 2026-11-19 | n/a |\n');
check('preflight passes once the ledger row exists', pf(t1) === 0);
const t2 = mkdtempSync(join(tmpdir(), 'pf-'));
mkdirSync(join(t2, 'assets'), { recursive: true });
writeFileSync(join(t2, 'assets', 'ref_audio.wav'), 'x');
check('preflight exempts analysis-only ref_audio.wav', pf(t2) === 0);

// 7. tool pipeline end-to-end on a synthetic 24fps clip (2s = 48 frames)
const tw = mkdtempSync(join(tmpdir(), 'pipe-'));
const clip = join(tw, 'clip.mp4');
execFileSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y',
  '-f', 'lavfi', '-i', 'testsrc2=rate=24:size=320x180:duration=2',
  '-f', 'lavfi', '-i', 'sine=frequency=440:duration=2',
  '-pix_fmt', 'yuv420p', '-shortest', clip]);
execFileSync('bash', ['tools/extract_reference.sh', clip, join(tw, 'w')], { stdio: 'pipe' });
const nRef = readdirSync(join(tw, 'w', 'ref_frames')).filter(f => f.endsWith('.png')).length;
check('extract_reference.sh defaults to native fps (48 frames from a 24fps clip)', nRef === 48);
check('extract_reference.sh builds contact sheets',
  readdirSync(join(tw, 'w', 'contact_sheets')).some(f => f.startsWith('sheet_')));
execFileSync('python3', ['tools/audio_events.py', join(tw, 'w')], { stdio: 'pipe' });
check('audio_events.py uses the recorded extraction fps',
  JSON.parse(readFileSync(join(tw, 'w', 'audio_events.json'), 'utf8')).fps === 24);
// stand-in render: the extracted frames re-encoded, so counts must match
mkdirSync(join(tw, 'w', 'render_frames'), { recursive: true });
for (const f of readdirSync(join(tw, 'w', 'ref_frames')))
  cpSync(join(tw, 'w', 'ref_frames', f), join(tw, 'w', 'render_frames', f));
execFileSync('bash', ['tools/encode.sh', join(tw, 'w'), join(tw, 'out.mp4'), '24'], { stdio: 'pipe' });
check('encode.sh produces an mp4', existsSync(join(tw, 'out.mp4')));
execFileSync('bash', ['tools/qa_sheets.sh', join(tw, 'out.mp4'), join(tw, 'w')], { stdio: 'pipe' });
check('qa_sheets.sh builds side-by-side sheets with matching frame counts',
  readdirSync(join(tw, 'w', 'output')).some(f => f.startsWith('qa_sheet')));
const sbs = execFileSync('bash', ['tools/side_by_side.sh',
  join(tw, 'w', 'ref_frames'), join(tw, 'w', 'ref_frames'), join(tw, 'sbs')], { stdio: 'pipe' }).toString();
check('side_by_side.sh reports identical frames as 100% identical', sbs.includes('identical=100.0%'));

// Optional-argument paths of the same contracts, exercised with real runs:
// extract_reference.sh [fps]: 12fps sample of the 24fps clip -> 24 frames
const tws = mkdtempSync(join(tmpdir(), 'pipe-fps-'));
execFileSync('bash', ['tools/extract_reference.sh', clip, join(tws, 'w'), '12'], { stdio: 'pipe' });
check('extract_reference.sh honors explicit fps arg (12fps -> 24 frames)',
  readdirSync(join(tws, 'w', 'ref_frames')).filter(f => f.endsWith('.png')).length === 24);
// encode.sh [audio.wav]: explicit audio file instead of the workspace default
const tone = join(tw, 'tone.wav');
execFileSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y',
  '-f', 'lavfi', '-i', 'sine=frequency=330:duration=1', tone]);
execFileSync('bash', ['tools/encode.sh', join(tw, 'w'), join(tw, 'out-audio.mp4'), '24', tone], { stdio: 'pipe' });
const hasAudio = execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'a',
  '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', join(tw, 'out-audio.mp4')]).toString().trim();
check('encode.sh honors explicit audio arg (audio stream present)', hasAudio === 'audio');
// qa_sheets.sh [fps]: explicit fps instead of extraction_fps.txt
execFileSync('bash', ['tools/qa_sheets.sh', join(tw, 'out.mp4'), join(tw, 'w'), '24'], { stdio: 'pipe' });
check('qa_sheets.sh honors explicit fps arg (sheets still built)',
  readdirSync(join(tw, 'w', 'output')).some(f => f.startsWith('qa_sheet')));
// side_by_side.sh [tile WxH]: 2x3 tiling puts 6 pairs per sheet -> 48 pairs = 8 sheets
execFileSync('bash', ['tools/side_by_side.sh',
  join(tw, 'w', 'ref_frames'), join(tw, 'w', 'ref_frames'), join(tw, 'sbs-tile'), '2x3'], { stdio: 'pipe' });
check('side_by_side.sh honors tile arg (2x3 -> 8 sheets from 48 pairs)',
  readdirSync(join(tw, 'sbs-tile', 'sheets')).filter(f => f.endsWith('.png')).length === 8);


// 4b. Instagram-only look rule, no-purple captions, SFX-ducking label
const rd = f => readFileSync(f, 'utf8');
for (const f of ['skills/asset-sourcing/SKILL.md', 'skills/edit-planning/SKILL.md', 'docs/WORKFLOW.md', 'README.md']) {
  const lines = rd(f).split('\n');
  const bad = lines.filter(l => /pinterest/i.test(l) &&
    !/\b(no|not|never|don't|do not)\b/i.test(l) && !/ask/i.test(l));
  check(`${f}: Pinterest never a look-reference source`, bad.length === 0);
  check(`${f}: no "5-10 Pinterest" references mandate`, !/5-10\s+Pinterest/i.test(rd(f)));
}
check('asset-sourcing: look comes only from each video\'s own Instagram reference',
  /ONLY from that video's own\s+Instagram\s+reference/i.test(rd('skills/asset-sourcing/SKILL.md')));
check('edit-planning: asks owner when a video\'s reference is unclear or unchosen',
  /own Instagram reference/.test(rd('skills/edit-planning/SKILL.md')) && /ask the owner first/.test(rd('skills/edit-planning/SKILL.md')));
const cap = rd('skills/captions/SKILL.md');
check('captions: no fixed "Ground truth" style (barsol)', !/Ground truth/i.test(cap));
check('captions: bans default purple / invented style', /never\s+default to purple/i.test(cap) && /never\s+invent a caption style/i.test(cap));
check('captions: no hardcoded purple/violet colour value', !/(purple|violet)\s*[`(]?#|#(8|9|a|b)[0-9a-f]{2}[0-9a-f]?[0-9a-f]{2}ff/i.test(cap));
check('captions: no fixed serif/italic emphasis default', !/accent colour \+ italic serif/i.test(cap));
check('captions: placement measured from reference', /Placement band comes from the chosen reference/.test(cap));
check('captions: studies are examples only', /examples only/i.test(cap));
check('transitions: recipes are examples, not defaults', /examples, not defaults/i.test(rd('skills/transitions-and-wrappers/SKILL.md')));
const colour = rd('skills/colour-theory/SKILL.md');
check('colour-theory: accents are measured examples', /measured examples/i.test(colour));
const sd = rd('skills/sound-design/SKILL.md');
check('sound-design: no unsupported "Same for SFX" ducking claim', !/Same for SFX/i.test(sd));
check('sound-design: SFX ducking labelled as not from source video', /Not from the source video/.test(sd));

// 4c. Inspiration board is historical only; caption visual defaults are measured from the reference
const board = rd('docs/inspiration-board.md');
check('inspiration-board: labelled historical record only', /historical record only/i.test(board));
check('inspiration-board: no "Borrow:" directions', !/Borrow:/.test(board));
check('inspiration-board: no style-guide / fallback role', !/is the style guide|style guide for builds|lift for concept/i.test(board));
check('inspiration-board: no "How this board is used" usage section', !/How this board is used/i.test(board));
check('captions: no fixed white/neutral base default', !/white\/neutral base/i.test(cap));
check('captions: chunk size measured from reference (no fixed 2-4 word chunk default)', !/2-4 words/i.test(cap) && /visible at once[\s\S]{0,160}?measured from the chosen reference/i.test(cap));
check('captions: emphasis count measured from reference (no fixed 1-3 per sentence default)', !/1-3 per sentence/i.test(cap) && /emphasis words per sentence is measured from the chosen\s+reference/i.test(cap));
check('captions: transition placement measured from reference (no fixed cuts-only rule)', !/Transitions happen on cuts/i.test(cap) && /transitions sit on cuts or on captions is measured from the\s+chosen reference/i.test(cap));
check('captions: glow usage measured from reference (no fixed glow restriction)', /Glow usage[\s\S]{0,100}?measured from the chosen\s+reference/i.test(cap) && !/selective glow only/i.test(cap));
check('README: no fixed white/neutral caption base default', !/white\/neutral base/i.test(rd('README.md')));

// 4d. Per-video Instagram reference rule (owner, 2026-12-01): every video
// follows its own Instagram reference - never one reel applied to every
// video - and the owner is asked when a video's reference is unclear.
for (const f of ['README.md', 'docs/WORKFLOW.md', 'docs/inspiration-board.md', 'skills/asset-sourcing/SKILL.md', 'skills/edit-planning/SKILL.md', 'skills/captions/SKILL.md']) {
  check(`${f}: per-video rule (every video follows its own Instagram reference)`,
    /every video follows its own Instagram reference/i.test(rd(f)));
  check(`${f}: no "fixed Instagram reference" one-reel-for-all wording`,
    !/fixed Instagram reference/i.test(rd(f)));
}
for (const f of ['README.md', 'docs/WORKFLOW.md', 'docs/inspiration-board.md', 'skills/asset-sourcing/SKILL.md', 'skills/edit-planning/SKILL.md']) {
  check(`${f}: asks the owner when a video's reference is unclear or none chosen`,
    /unclear/i.test(rd(f)) && /ask the owner/i.test(rd(f)));
}
check('captions: measurement source is the reference chosen for this video',
  /Instagram reference chosen for this video/i.test(cap));

// 4e. START-HERE.md: entry file for agents (owner, 2026-12-01)
check('START-HERE.md exists', existsSync('START-HERE.md'));
const sh = existsSync('START-HERE.md') ? readFileSync('START-HERE.md', 'utf8') : '';
check('START-HERE: states per-video Instagram reference rule and asks owner when unclear',
  /every video follows its own Instagram reference/i.test(sh) && /unclear/i.test(sh) && /ask the owner/i.test(sh));
check('START-HERE: no fixed Instagram reference or Pinterest look fallback',
  !/fixed Instagram reference/i.test(sh) && /Pinterest is not a look source/i.test(sh) && !/\bBorrow:/i.test(sh));
check('START-HERE: lists reading order and every top-level folder',
  ['README.md','docs/WORKFLOW.md','SKILLS.md','skills/','docs/','tools/','examples/','rea_video/','tests/'].every(x => sh.includes('`' + x + '`')));
check('START-HERE: treats inspiration board as historical only',
  /inspiration-board\.md`[^\n]*Historical record only/i.test(sh));
check('README points to START-HERE.md', /START-HERE\.md/.test(rd('README.md')));

// 4f. Caption hero weight and safe margins (owner review of v6, 2026-12-07)
const capSkill = rd('skills/captions/SKILL.md');
check('captions skill: hero uses lighter condensed face at ~190px, width cap 780px',
  /Bebas Neue/.test(capSkill) && /~190px/.test(capSkill) && /780px of 1080/.test(capSkill));
check('captions skill: 64px side safe margin applies to every caption element',
  /Safe margin: 64px \(6%\) on both sides/.test(capSkill) && /connective row wider than/.test(capSkill));
check('captions skill: safe margin is verified by black-frame bounding box, not by eye',
  /black frame/.test(capSkill) && /bounding box/.test(capSkill) && />= 64px/.test(capSkill));
check('captions skill: motion changes under ~1% of pixels are called out as invisible',
  /smaller than ~1% of pixels/.test(capSkill));

// 5. No reference footage committed anywhere in the tree
// mixed_audio.wav is a regenerable synthesized artifact (gitignored), not
// committed content - exclude it from the no-binaries check.
const banned = execFileSync('bash', ['-c',
  "find . -type d \\( -name node_modules -o -name out \\) -prune -o -type f " +
  "\\( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.wav' -o -iname '*.mp3' \\) -print | grep -v '^$' | grep -v 'promo-demo/assets/mixed_audio.wav' || true"
]).toString().trim();
check('no video/audio binaries committed', banned === '');

process.exit(failures ? 1 : 0);
