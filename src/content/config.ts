import { defineCollection, z } from 'astro:content'

const blog = defineCollection({
	// Type-check frontmatter using a schema
	schema: z.object({
		title: z.string(),
		description: z.string(),
		pubDate: z.coerce.date(),
		updatedDate: z.coerce.date().optional(),
		coverImageCredit: z.string().optional(),
		// Drafts show in `npm run dev` but are left out of the published site
		draft: z.boolean().default(false),
	}),
})

const publications = defineCollection({
	type: 'content',
	schema: z.object({
		title: z.string(),
		authors: z.string(),
		journal: z.string(),
		pubDate: z.coerce.date(),
		doi: z.string().url().optional(),
		url: z.string().url().optional(),
	}),
})

export const collections = {
	blog: blog,
	publications: publications,
}
