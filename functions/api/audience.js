import {pages,jobs} from '../audience-dimensions.mjs';

const allowedPages = new Set(pages), allowedJobs = new Set(jobs);
const fixed = {page:[''], temps_visible:[''], clic:['navigation','lien_externe'],
  format:['30s','3min'], recherche:['avec_resultat','sans_resultat']};
const homepage = new Set(['/','/en']);
const response = status => new Response(null,{status,headers:{'cache-control':'no-store'}});
export function dimension(obj) {
  if (!obj || typeof obj !== 'object' || Object.keys(obj).sort().join(',') !== 'd,e,lang,n,p') return null;
  const {e,d,n,lang} = obj;
  if (typeof obj.p !== 'string' || typeof d !== 'string' || !['fr','en'].includes(lang)) return null;
  const p = obj.p.replace(/\/index\.html$/,'/').replace(/\.html$/,'').replace(/(.+)\/$/,'$1');
  if (!allowedPages.has(p)) return null;
  if (e === 'fiche_metier' || e === 'recherche_metier') {
    if (!homepage.has(p) || !allowedJobs.has(d)) return null;
  } else if (typeof e !== 'string' || !Object.hasOwn(fixed,e) || !fixed[e].includes(d)) return null;
  if (e === 'temps_visible' ? !Number.isInteger(n) || n < 5 || n > 600 || n % 5 : n !== 0) return null;
  return {e,p,d,n,lang};
}
async function readLimited(request) {
  const reader = request.body?.getReader();
  if (!reader) throw Error();
  const buffer = new Uint8Array(1024);
  let length = 0;
  for (;;) {
    const {value,done} = await reader.read();
    if (done) break;
    if (length + value.length > buffer.length) { await reader.cancel(); throw Error(); }
    buffer.set(value,length);
    length += value.length;
  }
  return JSON.parse(new TextDecoder().decode(buffer.subarray(0,length)));
}
export async function onRequest({request,env}) {
  if (request.method !== 'POST') return response(405);
  const headers = request.headers, url = new URL(request.url);
  if (headers.get('origin') !== url.origin || !/^application\/json(?:;|$)/i.test(headers.get('content-type')||'')) return response(403);
  if (headers.get('sec-gpc') === '1' || headers.get('dnt') === '1') return response(204);
  const size = Number(headers.get('content-length')||0);
  if (size > 1024) return response(413);
  let d;
  try { d = dimension(await readLimited(request)); } catch { return response(400); }
  if (!d) return response(400);
  if (!env.BASCULE_AUDIENCE) return response(503);
  const day = new Date().toISOString().slice(0,10);
  try {
    await env.BASCULE_AUDIENCE.prepare(
      'INSERT INTO audience (jour, langue, page, evenement, dimension, nombre, secondes) VALUES (?,?,?,?,?,1,?) '+
      'ON CONFLICT(jour, langue, page, evenement, dimension) DO UPDATE SET nombre=nombre+1, secondes=secondes+excluded.secondes'
    ).bind(day,d.lang,d.p,d.e,d.d,d.n).run();
  } catch { return response(503); }
  return response(204);
}
