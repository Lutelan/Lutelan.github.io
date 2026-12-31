---
layout: default
title: Blog
permalink: /blogs/
---

<p class="eyebrow">Notes / projects / learning</p>
<h1>Blog<span class="accent">.</span></h1>

{% assign blog_posts = site.posts | where: "type", "blog" %}
{% if blog_posts.size > 0 %}
  <section class="blog-list" aria-label="Blog posts">
    {% for post in blog_posts %}
      <article class="blog-entry">
        <time class="blog-date" datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%B %-d, %Y" }}</time>
        <h2><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h2>
        {% if post.description %}<p>{{ post.description }}</p>{% endif %}
      </article>
    {% endfor %}
  </section>
{% else %}
  <p class="blog-empty">No blog posts yet.</p>
{% endif %}
