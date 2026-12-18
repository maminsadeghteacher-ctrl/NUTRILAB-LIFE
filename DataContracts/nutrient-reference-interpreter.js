'use strict';
/*
 * NUTRILAB LIFE — 16.10 type-aware reference interpreter.
 * Consumes an existing aggregate only. It never calculates intake or mutates diary data.
 */
const ROLES = Object.freeze({
  EAR:'adequacy', AR:'adequacy', RDA:'adequacy', PRI:'adequacy', AI:'adequacy', RI:'adequacy',
  DGE_RECOMMENDED_INTAKE:'adequacy', UL:'safety', NRV_LABELING:'labeling_only',
  DGE_ESTIMATED_VALUE:'display_only', DGE_GUIDELINE_VALUE:'display_only', OTHER:'display_only'
});
const DISPLAY_ONLY = new Set(['NRV_LABELING','DGE_ESTIMATED_VALUE','DGE_GUIDELINE_VALUE','OTHER']);
function out(status, ref, reason, extra={}) {
  return {status, scheme:ref?.scheme ?? null, referenceType:ref?.referenceType ?? null, reason, diagnosis:false, ...extra};
}
function populationMatch(p, profile) {
  if (!p || !profile) return {ok:false,reason:'population-or-profile-missing'};
  if (Number.isFinite(p.minAgeYears) && (!Number.isFinite(profile.ageYears)||profile.ageYears<p.minAgeYears)) return {ok:false,reason:'population-not-applicable'};
  if (Number.isFinite(p.maxAgeYears) && (!Number.isFinite(profile.ageYears)||profile.ageYears>p.maxAgeYears)) return {ok:false,reason:'population-not-applicable'};
  if (p.sex && p.sex!=='all' && String(p.sex).toLowerCase()!==String(profile.sex||'').toLowerCase()) return {ok:false,reason:'population-not-applicable'};
  if (p.lifeStage && p.lifeStage!=='general' && String(p.lifeStage).toLowerCase()!==String(profile.lifeStage||'').toLowerCase()) return {ok:false,reason:'population-not-applicable'};
  return {ok:true,reason:'population-match'};
}
function sameSet(a,b) {
  return Array.isArray(a)&&Array.isArray(b)&&a.length===b.length&&[...new Set(a)].sort().join('|')===[...new Set(b)].sort().join('|');
}
function evaluateNutrientReference({reference,source,intake,profile}) {
  if (!reference || typeof reference!=='object') return out('invalid-reference',null,'reference-missing');
  const type=reference.referenceType;
  if (!Object.hasOwn(ROLES,type)) return out('unsupported-reference-type',reference,'reference-type-not-supported');
  if (type==='NRV_LABELING' || reference.assessmentRole==='labeling_only') return out('display-only',reference,'food-labelling-benchmark-not-adequacy');
  if (DISPLAY_ONLY.has(type)) return out('source-native-display-only',reference,'no-generic-adequacy-rule');
  if (reference.assessmentRole!==ROLES[type]) return out('assessment-role-mismatch',reference,'reference-type-role-mismatch');
  if (reference.validationStatus!=='validated'||source?.licenseStatus!=='verified'||source?.contentStatus!=='validated-values') return out('source-not-approved',reference,'record-or-source-not-approved');
  if (reference.scheme && source.scheme && reference.scheme!==source.scheme) return out('source-scheme-mismatch',reference,'scheme-mismatch');
  if (reference.referenceSystemId && source.sourceId && reference.referenceSystemId!==source.sourceId) return out('source-system-mismatch',reference,'source-id-mismatch');
  if (!Number.isFinite(reference.value)||reference.value<0||!reference.unit) return out('invalid-reference',reference,'value-or-unit-invalid');
  const pop=populationMatch(reference.population,profile);
  if (!pop.ok) return out(pop.reason,reference,pop.reason);
  if (!intake || !Number.isFinite(intake.value)) return out('insufficient-data',reference,'unknown-intake-is-not-zero');
  if (intake.unit!==reference.unit) return out('unit-mismatch',reference,'no-implicit-unit-conversion');
  if (intake.quality!=='complete'||intake.estimatedContributions===true||!Number.isInteger(intake.includedDays)||intake.includedDays<1) return out('insufficient-coverage',reference,'complete-non-estimated-days-required');
  if (intake.usualIntakeModelled!==true) return out('requires-usual-intake-model',reference,'diary-mean-is-not-usual-intake');
  const common={intakeValue:intake.value,referenceValue:reference.value,unit:reference.unit,includedDays:intake.includedDays};
  switch(type) {
    case 'EAR': case 'AR':
      return out(intake.value<reference.value?'below-ear-ar-screening':'at-or-above-ear-ar-screening',reference,'population-screen-only-no-probability-or-diagnosis',common);
    case 'RDA': case 'PRI':
      return out(intake.value<reference.value?'below-rda-pri-inconclusive':'at-or-above-rda-pri',reference,'below-rda-pri-alone-does-not-establish-inadequacy',common);
    case 'AI':
      return out(intake.value<reference.value?'below-ai-inconclusive':'at-or-above-ai',reference,'below-ai-does-not-quantify-probability',common);
    case 'UL':
      if (intake.allSourcesCoverageComplete!==true||!sameSet(intake.exposureScope,reference.exposureScope)) return out('insufficient-ul-exposure-coverage',reference,'all-source-coverage-and-scope-match-required',common);
      return out(intake.value>reference.value?'above-ul-screen':'at-or-below-ul-screen',reference,'upper-limit-screen-only-not-diagnosis-or-safety-guarantee',common);
    case 'RI':
      if (!Number.isFinite(reference.rangeLower)||!Number.isFinite(reference.rangeUpper)||reference.rangeLower>reference.rangeUpper||!reference.basis) return out('insufficient-reference-definition',reference,'source-ri-range-and-basis-required',common);
      if (reference.rangeUnit!==intake.unit||reference.basis!==intake.basis) return out('unit-or-basis-mismatch',reference,'ri-unit-and-basis-must-match',common);
      return out(intake.value<reference.rangeLower?'below-ri-range':intake.value>reference.rangeUpper?'above-ri-range':'within-ri-range',reference,'source-defined-range-only',{...common,rangeLower:reference.rangeLower,rangeUpper:reference.rangeUpper,basis:reference.basis});
    case 'DGE_RECOMMENDED_INTAKE':
      return out('source-native-review-required',reference,'preserve-dge-category-no-rda-or-pri-equivalence',common);
    default: return out('source-native-display-only',reference,'no-supported-assessment-rule',common);
  }
}
module.exports={evaluateNutrientReference,populationMatch};
