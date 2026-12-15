import rss from '@astrojs/rss'
import { getPosts } from '../utils/posts'

export async function GET(context) {
	const blog = await getPosts()
	return rss({
		// `<title>` field in output xml
		title: 'Darwin Morales: Blog',
		// `<description>` field in output xml
		description:
			'Stories from fieldwork, research and conservation of Neotropical small mammals.',
		// Pull in your project "site" from the endpoint context
		// https://docs.astro.build/en/reference/api-reference/#site
		site: context.site,
		// Array of `<item>`s in output xml
		// See "Generating items" section for examples using content collections and glob imports
		items: blog.map((post) => ({
			title: post.data.title,
			pubDate: post.data.pubDate,
			description: post.data.description,
			// Compute RSS link from post `id`
			// This example assumes all posts are rendered as `/blog/[id]` routes
			link: `/blog/${post.id.replace('.md', '')}/`,
		})),
	})
}
