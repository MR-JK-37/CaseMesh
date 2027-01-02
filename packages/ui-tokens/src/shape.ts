/** Section 9.3. */
export const radius = {
  card: 24,
  tile: 18,
  input: 14,
  button: 16,
  pill: 999,
  badge: 6,
} as const;

export const spacing = {
  grid: 4,
  gutter: { mobile: 16, tablet: 24, desktop: 32 },
} as const;

export const elevation = {
  soft: "0 8px 24px rgba(10,46,69,.12)",
  tight: "0 2px 8px rgba(10,46,69,.08)",
  hover: "0 12px 32px rgba(10,46,69,.16)",
} as const;

export const motion = {
  stateMs: [180, 280] as const,
  spring: { damping: 18, stiffness: 220 },
  highlightFadeMs: 600,
  durationFastMs: 150,
  durationNormalMs: 250,
} as const;

export const zIndex = {
  base: 0,
  card: 1,
  header: 10,
  dropdown: 20,
  modal: 30,
  toast: 40,
  tooltip: 50,
} as const;

export type RadiusKey = keyof typeof radius;
export type ElevationKey = keyof typeof elevation;
export type ZIndexKey = keyof typeof zIndex;
export type SpacingKey = keyof typeof spacing;
export type MotionKey = keyof typeof motion;

export function getRadius(key: RadiusKey): number {
  return radius[key];
}

export function getElevation(key: ElevationKey): string {
  return elevation[key];
}

export function getSpacingGutter(screen: keyof typeof spacing.gutter): number {
  return spacing.gutter[screen];
}

export function getZIndex(key: ZIndexKey): number {
  return zIndex[key];
}

export function getMotionDuration(type: "fast" | "normal" | "highlight"): number {
  if (type === "fast") return motion.durationFastMs;
  if (type === "highlight") return motion.highlightFadeMs;
  return motion.durationNormalMs;
}

export function getSpringConfig(): { damping: number; stiffness: number } {
  return { ...motion.spring };
}

export function getGutterKeys(): (keyof typeof spacing.gutter)[] {
  return ["mobile", "tablet", "desktop"];
}

export function isValidRadiusKey(key: string): key is RadiusKey {
  return key in radius;
}

export function isValidElevationKey(key: string): key is ElevationKey {
  return key in elevation;
}

export function isValidZIndexKey(key: string): key is ZIndexKey {
  return key in zIndex;
}

export function isValidSpacingGutterKey(key: string): key is keyof typeof spacing.gutter {
  return key in spacing.gutter;
}

export function getGridStep(multiplier: number = 1): number {
  return spacing.grid * multiplier;
}

export function isValidMotionDurationKey(type: string): type is "fast" | "normal" | "highlight" {
  return type === "fast" || type === "normal" || type === "highlight";
}

export function getCardPadding(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 12;
  if (size === "lg") return 24;
  return 16;
}

export function getBorderWidth(type: "thin" | "medium" | "thick" = "thin"): number {
  if (type === "medium") return 2;
  if (type === "thick") return 4;
  return 1;
}

export function isValidBorderWidthKey(type: string): type is "thin" | "medium" | "thick" {
  return type === "thin" || type === "medium" || type === "thick";
}

export function getAvatarSize(size: "sm" | "md" | "lg" | "xl" = "md"): number {
  if (size === "sm") return 24;
  if (size === "lg") return 40;
  if (size === "xl") return 48;
  return 32;
}

export function isValidAvatarSizeKey(size: string): size is "sm" | "md" | "lg" | "xl" {
  return size === "sm" || size === "md" || size === "lg" || size === "xl";
}

export function getIconSize(size: "sm" | "md" | "lg" | "xl" = "md"): number {
  if (size === "sm") return 16;
  if (size === "lg") return 24;
  if (size === "xl") return 32;
  return 20;
}

export function isValidIconSizeKey(size: string): size is "sm" | "md" | "lg" | "xl" {
  return size === "sm" || size === "md" || size === "lg" || size === "xl";
}

export function getBadgeHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 20;
  if (size === "lg") return 28;
  return 24;
}

export function isValidBadgeSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getButtonHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 32;
  if (size === "lg") return 48;
  return 40;
}

export function isValidButtonSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getInputHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 32;
  if (size === "lg") return 48;
  return 40;
}

export function isValidInputSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getChipHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 24;
  if (size === "lg") return 32;
  return 28;
}

export function isValidChipSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getModalMaxWidth(size: "sm" | "md" | "lg" | "xl" = "md"): number {
  if (size === "sm") return 400;
  if (size === "lg") return 720;
  if (size === "xl") return 960;
  return 560;
}

export function isValidModalSizeKey(size: string): size is "sm" | "md" | "lg" | "xl" {
  return size === "sm" || size === "md" || size === "lg" || size === "xl";
}

export function getDrawerWidth(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 280;
  if (size === "lg") return 480;
  return 360;
}

export function isValidDrawerSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getTableRowHeight(density: "compact" | "comfortable" | "spacious" = "comfortable"): number {
  if (density === "compact") return 36;
  if (density === "spacious") return 60;
  return 48;
}

export function isValidTableDensityKey(density: string): density is "compact" | "comfortable" | "spacious" {
  return density === "compact" || density === "comfortable" || density === "spacious";
}

export function getTooltipMaxWidth(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 200;
  if (size === "lg") return 360;
  return 280;
}

export function isValidTooltipSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getToastMaxWidth(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 320;
  if (size === "lg") return 520;
  return 420;
}

export function isValidToastSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getSidebarWidth(state: "collapsed" | "expanded" = "expanded"): number {
  return state === "collapsed" ? 64 : 260;
}

export function isValidSidebarStateKey(state: string): state is "collapsed" | "expanded" {
  return state === "collapsed" || state === "expanded";
}

export function getHeaderHeight(size: "compact" | "default" = "default"): number {
  return size === "compact" ? 48 : 64;
}

export function isValidHeaderSizeKey(size: string): size is "compact" | "default" {
  return size === "compact" || size === "default";
}

export function getTabHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 32;
  if (size === "lg") return 48;
  return 40;
}

export function isValidTabSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getPopoverMaxWidth(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 240;
  if (size === "lg") return 420;
  return 320;
}

export function isValidPopoverSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getSwitchTrackWidth(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 32;
  if (size === "lg") return 56;
  return 44;
}

export function isValidSwitchSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getCheckboxSize(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 16;
  if (size === "lg") return 24;
  return 20;
}

export function isValidCheckboxSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getRadioSize(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 16;
  if (size === "lg") return 24;
  return 20;
}

export function isValidRadioSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getSkeletonHeight(variant: "text" | "title" | "card" = "text"): number {
  if (variant === "title") return 24;
  if (variant === "card") return 120;
  return 16;
}

export function isValidSkeletonVariantKey(variant: string): variant is "text" | "title" | "card" {
  return variant === "text" || variant === "title" || variant === "card";
}

export function getProgressHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 4;
  if (size === "lg") return 12;
  return 8;
}

export function isValidProgressSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getDividerThickness(variant: "hairline" | "strong" = "hairline"): number {
  return variant === "strong" ? 2 : 1;
}

export function isValidDividerVariantKey(variant: string): variant is "hairline" | "strong" {
  return variant === "hairline" || variant === "strong";
}

export function getSpinnerSize(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 16;
  if (size === "lg") return 36;
  return 24;
}

export function isValidSpinnerSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getBannerPadding(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 8;
  if (size === "lg") return 16;
  return 12;
}

export function isValidBannerSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getBreadcrumbGap(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 4;
  if (size === "lg") return 12;
  return 8;
}

export function isValidBreadcrumbSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getPaginationButtonSize(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 28;
  if (size === "lg") return 44;
  return 36;
}

export function isValidPaginationSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getStepperDotSize(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 8;
  if (size === "lg") return 16;
  return 12;
}

export function isValidStepperSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getAccordionHeaderHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 40;
  if (size === "lg") return 56;
  return 48;
}

export function isValidAccordionSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getTagHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 20;
  if (size === "lg") return 28;
  return 24;
}

export function isValidTagSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getSectionGap(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 16;
  if (size === "lg") return 32;
  return 24;
}

export function isValidSectionGapKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getAlertPadding(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 10;
  if (size === "lg") return 18;
  return 14;
}

export function isValidAlertSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getListItemHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 36;
  if (size === "lg") return 56;
  return 44;
}

export function isValidListItemSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getMenuMaxHeight(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 200;
  if (size === "lg") return 440;
  return 320;
}

export function isValidMenuSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getNavBarHeight(size: "compact" | "default" = "default"): number {
  return size === "compact" ? 48 : 60;
}

export function isValidNavBarSizeKey(size: string): size is "compact" | "default" {
  return size === "compact" || size === "default";
}

export function getDialogPadding(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 16;
  if (size === "lg") return 32;
  return 24;
}

export function isValidDialogPaddingKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getChipGap(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return 4;
  if (size === "lg") return 8;
  return 6;
}

export function isValidChipGapKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getCardBorderRadius(size: "sm" | "md" | "lg" = "md"): number {
  if (size === "sm") return radius.tile;
  if (size === "lg") return 32;
  return radius.card;
}

export function isValidCardSizeKey(size: string): size is "sm" | "md" | "lg" {
  return size === "sm" || size === "md" || size === "lg";
}

export function getButtonBorderRadius(variant: "sm" | "md" | "pill" = "md"): number {
  if (variant === "sm") return radius.input;
  if (variant === "pill") return radius.pill;
  return radius.button;
}

export function isValidButtonRadiusKey(variant: string): variant is "sm" | "md" | "pill" {
  return variant === "sm" || variant === "md" || variant === "pill";
}

export function getTileBorderRadius(): number {
  return radius.tile;
}

export function getInputBorderRadius(): number {
  return radius.input;
}

export function getBadgeBorderRadius(): number {
  return radius.badge;
}

export function getPillBorderRadius(): number {
  return radius.pill;
}

export function getElevationKeys(): ElevationKey[] {
  return Object.keys(elevation) as ElevationKey[];
}

export function getRadiusKeys(): RadiusKey[] {
  return Object.keys(radius) as RadiusKey[];
}

export function getZIndexKeys(): ZIndexKey[] {
  return Object.keys(zIndex) as ZIndexKey[];
}

export function getMotionDurationKeys(): ("fast" | "normal" | "highlight")[] {
  return ["fast", "normal", "highlight"];
}

export function getSpringDamping(): number {
  return motion.spring.damping;
}

export function getSpringStiffness(): number {
  return motion.spring.stiffness;
}

export function getFastMotionDuration(): number {
  return motion.durationFastMs;
}

export function getNormalMotionDuration(): number {
  return motion.durationNormalMs;
}

export function getHighlightFadeDuration(): number {
  return motion.highlightFadeMs;
}

export function getCardRadius(): number {
  return radius.card;
}

export function getTileRadius(): number {
  return radius.tile;
}

export function getInputRadius(): number {
  return radius.input;
}

export function getButtonRadius(): number {
  return radius.button;
}

export function getPillRadius(): number {
  return radius.pill;
}

export function getBadgeRadius(): number {
  return radius.badge;
}

export function getSoftElevation(): string {
  return elevation.soft;
}

export function getTightElevation(): string {
  return elevation.tight;
}

export function getHoverElevation(): string {
  return elevation.hover;
}

export function getMobileGutter(): number {
  return spacing.gutter.mobile;
}

export function getDesktopGutter(): number {
  return spacing.gutter.desktop;
}

export function getTabletGutter(): number {
  return spacing.gutter.tablet;
}

export function getModalZIndex(): number {
  return zIndex.modal;
}

export function getToastZIndex(): number {
  return zIndex.toast;
}

export function getTooltipZIndex(): number {
  return zIndex.tooltip;
}

export function getHeaderZIndex(): number {
  return zIndex.header;
}

export function getDropdownZIndex(): number {
  return zIndex.dropdown;
}

export function getCardZIndex(): number {
  return zIndex.card;
}

export function getBaseZIndex(): number {
  return zIndex.base;
}

export function getGridSize(): number {
  return spacing.grid;
}

export function getCardRadiusValue(): number {
  return radius.card;
}

export function getTileRadiusValue(): number {
  return radius.tile;
}

export function getInputRadiusValue(): number {
  return radius.input;
}

export function getButtonRadiusValue(): number {
  return radius.button;
}

export function getPillRadiusValue(): number {
  return radius.pill;
}

export function getBadgeRadiusValue(): number {
  return radius.badge;
}

export function getSoftElevationValue(): string {
  return elevation.soft;
}

export function getTightElevationValue(): string {
  return elevation.tight;
}

export function getHoverElevationValue(): string {
  return elevation.hover;
}

export function getMobileGutterValue(): number {
  return spacing.gutter.mobile;
}

export function getTabletGutterValue(): number {
  return spacing.gutter.tablet;
}

export function getDesktopGutterValue(): number {
  return spacing.gutter.desktop;
}

export function getModalZIndexValue(): number {
  return zIndex.modal;
}

export function getToastZIndexValue(): number {
  return zIndex.toast;
}

export function getTooltipZIndexValue(): number {
  return zIndex.tooltip;
}

export function getHeaderZIndexValue(): number {
  return zIndex.header;
}

export function getDropdownZIndexValue(): number {
  return zIndex.dropdown;
}

export function getCardZIndexValue(): number {
  return zIndex.card;
}

export function getBaseZIndexValue(): number {
  return zIndex.base;
}

export function getGridSizeValue(): number {
  return spacing.grid;
}

export function getFastMotionDurationValue(): number {
  return motion.durationFastMs;
}

export function getNormalMotionDurationValue(): number {
  return motion.durationNormalMs;
}

export function getHighlightFadeDurationValue(): number {
  return motion.highlightFadeMs;
}

export function getSpringDampingValue(): number {
  return motion.spring.damping;
}

export function getSpringStiffnessValue(): number {
  return motion.spring.stiffness;
}

export function getCardPaddingSmValue(): number {
  return 12;
}

export function getCardPaddingMdValue(): number {
  return 16;
}

export function getCardPaddingLgValue(): number {
  return 24;
}

export function getBorderWidthThinValue(): number {
  return 1;
}

export function getBorderWidthMediumValue(): number {
  return 2;
}

export function getBorderWidthThickValue(): number {
  return 4;
}

export function getAvatarSizeSmValue(): number {
  return 24;
}

export function getAvatarSizeMdValue(): number {
  return 32;
}

export function getAvatarSizeLgValue(): number {
  return 40;
}

export function getAvatarSizeXlValue(): number {
  return 48;
}

export function getHighlightFadeMsValue(): number {
  return motion.highlightFadeMs;
}

export function getIconSizeSmValue(): number {
  return 16;
}

export function getIconSizeMdValue(): number {
  return 20;
}

export function getIconSizeLgValue(): number {
  return 24;
}

export function getBadgeHeightSmValue(): number {
  return 18;
}

export function getBadgeHeightMdValue(): number {
  return 22;
}

export function getBadgeHeightLgValue(): number {
  return 26;
}

export function getButtonHeightSmValue(): number {
  return 32;
}

export function getButtonHeightMdValue(): number {
  return 40;
}
