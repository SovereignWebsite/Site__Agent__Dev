/* build-page.mjs: puts the page together in _site/. No packages, no network: files are copied, and nothing is changed. */
import { cpSync, mkdirSync, rmSync } from 'node:fs'
rmSync('_site', { recursive: true, force: true }); mkdirSync('_site')
cpSync('page', '_site', { recursive: true }); cpSync('skill/scripts/src', '_site/src', { recursive: true }); cpSync('examples/label-good.png', '_site/label.png')
