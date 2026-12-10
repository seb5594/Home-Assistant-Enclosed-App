import fs from 'node:fs';

const [target, viteConfigTarget, routerTarget, httpClientModelsTarget] = process.argv.slice(2);
if (!target || !viteConfigTarget || !routerTarget || !httpClientModelsTarget) {
  throw new Error(
    'Usage: node customize-upstream.mjs <app-layout.tsx> <vite.config.ts> <index.tsx> <http-client.models.ts>',
  );
}

const source = fs.readFileSync(target, 'utf8');
const startMarker = 'export const Footer: Component = () => {';
const endMarker = 'export const AppLayout: ParentComponent = (props) => {';
const start = source.indexOf(startMarker);
const end = source.indexOf(endMarker);

if (start < 0 || end < 0 || end <= start) {
  throw new Error(`Could not locate the upstream Footer/AppLayout boundary in ${target}`);
}

const footer = `export const Footer: Component = () => {
  const { t } = useI18n();

  return (
    <footer class="bg-surface border-t border-border py-6 px-6 text-center text-muted-foreground">
      <div class="flex flex-col sm:flex-row items-center justify-center gap-x-3 gap-y-1 text-sm">
        <div>
          {t('footer.crafted-by')}
          {' '}
          <Button variant="link" as="a" href="https://corentin.tech" target="_blank" rel="noopener noreferrer" class="p-0 text-muted-foreground underline hover:text-primary transition font-normal h-auto">Corentin Thomasset</Button>.
        </div>
        <div>
          {t('footer.source-code')}
          {' '}
          <Button variant="link" as="a" href="https://github.com/CorentinTh/enclosed" target="_blank" rel="noopener noreferrer" class="p-0 text-muted-foreground underline hover:text-primary transition font-normal h-auto">{t('footer.github')}</Button>.
        </div>
        <div>
          {t('footer.version')}
          {' '}
          <Button variant="link" as="a" href="https://github.com/CorentinTh/enclosed/releases" target="_blank" rel="noopener noreferrer" class="p-0 text-muted-foreground underline hover:text-primary transition font-normal h-auto">v{buildTimeConfig.enclosedVersion}</Button>
        </div>
      </div>

      <div class="mt-4 border-t border-border/60 pt-4 flex flex-wrap items-center justify-center gap-2">
        <a href="https://github.com/seb5594/Home-Assistant-Hub" target="_blank" rel="noopener noreferrer" class="text-muted-foreground underline hover:text-primary transition">Take a look at my other Home Assistant Projects!</a>
        <span aria-hidden="true">·</span>
        <a href="https://PayPal.me/seb5594" target="_blank" rel="noopener noreferrer" class="text-muted-foreground underline hover:text-primary transition">☕ Support my work 🍺</a>
      </div>

      <div class="mt-2 flex flex-col items-center gap-1">
        <a href="https://github.com/seb5594/Home-Assistant-Enclosed-App" target="_blank" rel="noopener noreferrer" class="text-muted-foreground underline hover:text-primary transition">Application developed by seb5594 (Sebastian Schmidt)</a>
        <a href="https://github.com/seb5594" target="_blank" rel="noopener noreferrer" class="text-muted-foreground underline hover:text-primary transition">Made with ❤️‍🔥 in Germany 🇩🇪</a>
      </div>
    </footer>
  );
};

`;

fs.writeFileSync(target, source.slice(0, start) + footer + source.slice(end), 'utf8');
console.log(`Customized Enclosed footer in ${target}`);

function replaceOnce(file, search, replacement, description) {
  const fileSource = fs.readFileSync(file, 'utf8');
  if (!fileSource.includes(search)) {
    throw new Error(`Could not locate ${description} in ${file}`);
  }

  fs.writeFileSync(file, fileSource.replace(search, replacement), 'utf8');
  console.log(`Customized ${description} in ${file}`);
}

replaceOnce(
  viteConfigTarget,
  'export default defineConfig({\n',
  "export default defineConfig({\n  base: './',\n",
  'Vite base path',
);

replaceOnce(
  routerTarget,
  `      <Router\n        children={getRoutes()}`,
  `      <Router\n        base={new URL('.', window.location.href).pathname.replace(/\\/$/, '')}\n        children={getRoutes()}`,
  'Ingress router base path',
);

replaceOnce(
  httpClientModelsTarget,
  '  origin = window.location.origin,\n',
  '  origin = window.location.href,\n',
  'Ingress-relative API base URL',
);
