---
# HOW TO WRITE A NEW POST
# 1. Copy this file into the same folder (src/content/blog/) and give the copy a
#    short name without spaces, e.g. lost-shrew.md. That name becomes the address:
#    dmmoralesmar.github.io/blog/lost-shrew/
#    (Files starting with "_", like this one, never appear on the site.)
# 2. Cover image (optional): save it as src/assets/blogimages/lost-shrew/cover.jpg
#    (folder name = file name of the post, without .md).
# 3. Fill in the fields below and write the post under the second "---" line.
# 4. Keep "draft: true" while writing: the post shows in the local preview but not
#    on the published site. Delete that line when it is ready to go online.
draft: true
title: 'Title of the post'
description: 'One or two sentences that appear on the blog page and in link previews.'
pubDate: '2026-12-15'
coverImageCredit: 'Photo: Name of the photographer'
---

First paragraph of the post. Species names go in italics with underscores:
_Cryptotis brachyonyx_. Bold text uses two asterisks: **important**.

## A section heading

Headings that start with "##" appear in the table of contents beside the post.

To add a photo with a caption, save it in the post's image folder and write
(delete this example line if the post has no photos, or the site will not build):

![Short description of the photo for screen readers](../../assets/blogimages/lost-shrew/photo-1.jpg 'Caption shown under the photo.')

A link looks like this: [LSU Museum of Natural Science](https://www.lsu.edu/mns/).

## Another section

> A quote or a highlighted sentence goes after a ">" sign.

- A list item
- Another list item
