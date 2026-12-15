import { getCollection } from 'astro:content'

/**
 * Blog posts, newest first. Posts marked `draft: true` appear only in the
 * local preview (`npm run dev`), never on the published site.
 */
export async function getPosts() {
	const posts = await getCollection(
		'blog',
		({ data }) => import.meta.env.DEV || !data.draft
	)
	return posts.sort(
		(a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf()
	)
}
