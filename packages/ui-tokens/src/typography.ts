/**
 * Section 9.3. Web font choice (Urbanist vs Plus Jakarta Sans) logged in
 * docs/decision-log.md after an eyeball comparison against
 * ui-refrence-iamge.png — defaulting to Plus Jakarta Sans pending that
 * review; both are SIL OFL and self-hostable. Noto Sans Devanagari / Noto
 * Sans Tamil are fallbacks so hi/ta never render in tofu (never shipped to
 * native apps — iOS uses SF Pro / Dynamic Type, Android uses Roboto Flex).
 */
export const fontFamily = {
  web: '"Plus Jakarta Sans", "Noto Sans Devanagari", "Noto Sans Tamil", system-ui, sans-serif',
} as const;

export const scale = [12, 14, 16, 18, 20, 24, 32, 40] as const;
export const weight = { regular: 400, medium: 500, semibold: 600, bold: 700 } as const;
export const lineHeight = { tight: 1.25, normal: 1.5, relaxed: 1.75 } as const;
export const letterSpacing = { tighter: "-0.02em", tight: "-0.01em", normal: "0em", wide: "0.02em" } as const;

export type LetterSpacingKey = keyof typeof letterSpacing;
export type FontWeightKey = keyof typeof weight;
export type FontFamilyKey = keyof typeof fontFamily;
export type LineHeightKey = keyof typeof lineHeight;

export function getFontWeight(key: FontWeightKey): number {
  return weight[key];
}

export function getLineHeight(key: LineHeightKey): number {
  return lineHeight[key];
}

export function getLetterSpacing(key: LetterSpacingKey): string {
  return letterSpacing[key];
}

export function getScaleStep(step: number): number {
  const index = Math.max(0, Math.min(step, scale.length - 1));
  return scale[index];
}

export function isValidFontWeightKey(key: string): key is FontWeightKey {
  return key in weight;
}

export function isValidLineHeightKey(key: string): key is LineHeightKey {
  return key in lineHeight;
}

export function isValidLetterSpacingKey(key: string): key is LetterSpacingKey {
  return key in letterSpacing;
}

export function isValidFontFamilyKey(key: string): key is FontFamilyKey {
  return key in fontFamily;
}

export function getFontScaleCount(): number {
  return scale.length;
}

export function getMinFontScaleSize(): number {
  return scale[0];
}

export function getMaxFontScaleSize(): number {
  return scale[scale.length - 1];
}

export function getDefaultFontFamily(): string {
  return fontFamily.web;
}

export function getDefaultLineHeight(): number {
  return lineHeight.normal;
}

export function getDefaultFontWeight(): number {
  return weight.regular;
}

export function getDefaultLetterSpacing(): string {
  return letterSpacing.normal;
}

export function getFontWeightKeys(): FontWeightKey[] {
  return Object.keys(weight) as FontWeightKey[];
}

export function getLineHeightKeys(): LineHeightKey[] {
  return Object.keys(lineHeight) as LineHeightKey[];
}

export function getLetterSpacingKeys(): LetterSpacingKey[] {
  return Object.keys(letterSpacing) as LetterSpacingKey[];
}
