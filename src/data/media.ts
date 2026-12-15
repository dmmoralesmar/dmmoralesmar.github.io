// Press coverage and outreach shown on /media.
// To add a story, copy one block in `news`, edit it, and save: the page sorts
// by date (newest first). `featured` stays pinned at the top.

export type NewsItem = {
	date: string // YYYY-MM-DD
	outlet: string
	title: string // headline as published
	summary: string // one line in English
	url: string
	lang?: string // language of the headline (default 'es')
}

export const featured = {
	date: '2025-07-12',
	outlet: 'El Espectador (print edition)',
	label: 'Rediscovery',
	title:
		'El “topo” que se creía extinto, pero fue encontrado en Cundinamarca un siglo después',
	summary:
		'Nothing had been known of the Eastern Cordillera small-eared shrew (Cryptotis brachyonyx) since 1925. After a century in which it was presumed extinct, our team found it again close to Bogotá.',
	pdf: '/media/el-espectador-2025-topo.pdf',
}

export const news: NewsItem[] = [
	{
		date: '2026-01-15',
		outlet: 'El Espectador',
		title:
			'Hay un nuevo género de venado y vive en Colombia: “es un linaje único en el mundo”',
		summary:
			'DNA analyses showed that the dwarf red brocket of the Colombian Andes belongs to a new genus of deer.',
		url: 'https://www.elespectador.com/ciencia/hay-un-nuevo-genero-de-venado-y-vive-en-colombia-es-un-linaje-unico-en-el-mundo/',
	},
	{
		date: '2024-01-04',
		outlet: 'El Espectador',
		title:
			'¿Qué hace un venado asiático en Antioquia? Se teme que sea otro invasor',
		summary:
			'Rumoured for 15 years, the presence of an introduced Asian deer in Colombia was finally confirmed.',
		url: 'https://www.elespectador.com/ambiente/bibo/que-hace-un-venado-asiatico-en-antioquia-se-teme-que-sea-otro-invasor/',
	},
	{
		date: '2023-12-22',
		outlet: 'Instituto Humboldt',
		title:
			'Colombia suma una nueva especie de murciélago: subespecie asciende a especie',
		summary:
			'Research started in 2014 showed that a bat long treated as a subspecies is a full species.',
		url: 'https://www.humboldt.org.co/noticias/colombia-suma-una-nueva-especie-de-murcielago-subespecie-asciende-a-especie',
	},
	{
		date: '2023-09-03',
		outlet: 'El Espectador',
		title:
			'El hallazgo de un nuevo felino en Colombia parece que fue “gato por liebre”',
		summary:
			'A recently announced “new” cat species from Colombia turned out to be a mirage.',
		url: 'https://www.elespectador.com/ciencia/el-hallazgo-de-un-nuevo-felino-en-colombia-parece-que-fue-gato-por-liebre/',
	},
	{
		date: '2021-06-24',
		outlet: 'El Espectador',
		title: 'Describen una nueva especie de murciélago en Colombia',
		summary: 'A new bat species described from the Colombian Andes.',
		url: 'https://www.elespectador.com/ciencia/describen-una-nueva-especie-de-murcielago-en-colombia/',
	},
	{
		date: '2021-03-11',
		outlet: 'El Espectador',
		title: 'Vampyressa voragine, nueva especie descrita para Colombia',
		summary:
			'A new fruit-eating yellow-eared bat, described and first seen in Casanare.',
		url: 'https://www.elespectador.com/ambiente/vampyressa-voragine-nueva-especie-descrita-para-colombia-article/',
	},
	{
		date: '2019-06-28',
		outlet: 'El Espectador',
		title: 'Registran nuevas especies de murciélagos para Colombia',
		summary:
			'Five species of Micronycteris bats newly recognised for Colombia.',
		url: 'https://www.elespectador.com/ciencia/registran-nuevas-especies-de-murcielagos-para-colombia-article-868245/',
	},
	{
		date: '2025-02-07',
		outlet: 'El Espectador',
		title:
			'Descubrieron una nueva especie de puercoespín que solo se encuentra en Colombia',
		summary:
			'A new endemic species of pourcopine is discovered from the Caribbean coast and the Magdalena River valley',
		url: 'https://www.elespectador.com/ambiente/descubrieron-una-nueva-especie-de-puercoespin-que-solo-se-encuentra-en-colombia/',
	},
]

export const instagram = [
	'https://www.instagram.com/p/DcPKVe5mSq5/',
	'https://www.instagram.com/p/Dgk4djfAGfV/',
	'https://www.instagram.com/reel/DGA478btJok/',
	'https://www.instagram.com/p/DMGq3LavtY2/',
	'https://www.instagram.com/reel/DMtqur0uLzP/',
]
