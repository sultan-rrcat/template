// src/lib/utils.ts
// Tailwind class merging helper used by all shadcn/ui components.

import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
