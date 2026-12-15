# dmmoralesmar.github.io

Personal website of Darwin M. Morales Martínez, built with [Astro](https://astro.build)
on the [Saral theme](https://github.com/yashjawale/saral-theme-astro) by Yash Jawale (MIT licence, see `LICENSE`).

## Work on the site

```sh
npm install      # first time only
npm run dev      # preview at http://localhost:4321
npm run build    # production build in ./dist
```

## Where things live

| What                           | File                                                                                |
| ------------------------------ | ----------------------------------------------------------------------------------- |
| Menu, social links, site title | `src/consts.ts`                                                                     |
| Pages                          | `src/pages/` (`index`, `research`, `publications`, `media`, `blog/`, `photography`) |
| Publications (one file each)   | `src/content/publications/` (created by `generate_pubs.py`)                         |
| Blog posts                     | `src/content/blog/`; add `draft: true` to hide a post on the live site              |
| News on the Media page         | `src/data/media.ts`                                                                 |
| Fieldwork map points           | `src/data/localities.json`                                                          |
| Images                         | `src/assets/`                                                                       |

Pushing to `main` publishes the site through GitHub Actions (`.github/workflows/deploy.yml`).
