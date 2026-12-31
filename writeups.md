---
layout: default
title: Writeups
permalink: /writeups/
---

<section class="writeups-board" aria-label="CTF writeups">
  <nav class="category-tabs" aria-label="Filter writeups by category">
    {% assign writeup_categories = "reversing,crypto,forensics,web,pwn,osint,misc" | split: "," %}
    {% assign all_count = 0 %}
    {% for post in site.posts %}{% if post.type == 'writeup' %}{% assign all_count = all_count | plus: 1 %}{% endif %}{% endfor %}
    <button class="category-tab is-active" type="button" data-category="all" aria-pressed="true">All <span>{{ all_count }}</span></button>
    {% for category in writeup_categories %}
      {% assign category_count = 0 %}
      {% for post in site.posts %}
        {% if post.type == 'writeup' and post.categories contains category %}{% assign category_count = category_count | plus: 1 %}{% endif %}
      {% endfor %}
      <button class="category-tab" type="button" data-category="{{ category }}" aria-pressed="false">{{ category | capitalize }} <span>{{ category_count }}</span></button>
    {% endfor %}
  </nav>

  <div class="writeups-table-wrap">
    <table class="writeups-table">
      <thead>
        <tr>
          <th scope="col">Challenge</th>
          <th scope="col">Details</th>
          <th scope="col">Event</th>
          <th scope="col">Category</th>
        </tr>
      </thead>
      <tbody>
        {% assign visible_writeups = 0 %}
        {% for post in site.posts %}
          {% if post.type == 'writeup' %}
            {% assign visible_writeups = visible_writeups | plus: 1 %}
            {% assign row_category = 'misc' %}
            {% for category in writeup_categories %}
              {% if post.categories contains category %}{% assign row_category = category %}{% endif %}
            {% endfor %}
            <tr class="writeup-row" data-category="{{ row_category }}">
              <td><a class="writeup-title" href="{{ post.url | relative_url }}">{{ post.title }}</a></td>
              <td>{{ post.description | default: post.excerpt | strip_html | truncatewords: 12 }}</td>
              <td>{{ post.event | default: "—" }}</td>
              <td class="writeup-category">{{ row_category | capitalize }}</td>
            </tr>
          {% endif %}
        {% endfor %}
        <tr class="empty-writeups"{% if visible_writeups > 0 %} hidden{% endif %}><td colspan="4">No writeups yet.</td></tr>
      </tbody>
    </table>
  </div>
</section>

<script>
  const categoryTabs = document.querySelectorAll('.category-tab');
  const writeupRows = document.querySelectorAll('.writeup-row');
  const emptyWriteups = document.querySelector('.empty-writeups');

  categoryTabs.forEach((tab) => {
    tab.addEventListener('click', () => {
      categoryTabs.forEach((item) => {
        const selected = item === tab;
        item.classList.toggle('is-active', selected);
        item.setAttribute('aria-pressed', String(selected));
      });

      let visibleCount = 0;
      writeupRows.forEach((row) => {
        const visible = tab.dataset.category === 'all' || row.dataset.category === tab.dataset.category;
        row.hidden = !visible;
        if (visible) visibleCount += 1;
      });
      emptyWriteups.hidden = visibleCount > 0;
      emptyWriteups.firstElementChild.textContent = visibleCount > 0
        ? ''
        : tab.dataset.category === 'all' ? 'No writeups yet.' : `No ${tab.textContent.trim().replace(/\s+\d+$/, '')} writeups yet.`;
    });
  });
</script>
