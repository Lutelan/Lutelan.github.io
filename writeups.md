---
layout: default
title: Writeups
permalink: /writeups/
---

<section class="writeups-board" aria-label="CTF writeups">
  {% assign writeup_categories = "reversing,crypto,forensics,web,pwn,osint,misc" | split: "," %}
  {% assign writeup_events = site.posts | where: "type", "writeup" | map: "event" | compact | uniq | sort %}
  {% assign all_count = 0 %}
  {% for post in site.posts %}{% if post.type == 'writeup' %}{% assign all_count = all_count | plus: 1 %}{% endif %}{% endfor %}

  <div class="writeup-filter-switch" role="group" aria-label="Choose writeup filters">
    <button class="filter-mode-button is-active" type="button" data-mode="category" aria-pressed="true">Categories</button>
    <button class="filter-mode-button" type="button" data-mode="event" aria-pressed="false">CTFs</button>
  </div>

  <nav class="category-tabs" data-filter-list="category" aria-label="Filter writeups by category">
    <button class="category-tab is-active" type="button" data-mode="category" data-value="all" data-label="All" aria-pressed="true">All <span>{{ all_count }}</span></button>
    {% for category in writeup_categories %}
      {% assign category_count = 0 %}
      {% for post in site.posts %}
        {% if post.type == 'writeup' and post.categories contains category %}{% assign category_count = category_count | plus: 1 %}{% endif %}
      {% endfor %}
      <button class="category-tab" type="button" data-mode="category" data-value="{{ category }}" data-label="{{ category | capitalize }}" aria-pressed="false">{{ category | capitalize }} <span>{{ category_count }}</span></button>
    {% endfor %}
  </nav>

  <nav class="category-tabs" data-filter-list="event" aria-label="Filter writeups by CTF" hidden>
    <button class="category-tab is-active" type="button" data-mode="event" data-value="all" data-label="All" aria-pressed="true">All <span>{{ all_count }}</span></button>
    {% for event in writeup_events %}
      {% assign event_count = 0 %}
      {% for post in site.posts %}
        {% if post.type == 'writeup' and post.event == event %}{% assign event_count = event_count | plus: 1 %}{% endif %}
      {% endfor %}
      <button class="category-tab" type="button" data-mode="event" data-value="{{ event | escape }}" data-label="{{ event | escape }}" aria-pressed="false">{{ event }} <span>{{ event_count }}</span></button>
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
            <tr class="writeup-row" data-category="{{ row_category }}" data-event="{{ post.event | default: '' | escape }}">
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
  const modeButtons = document.querySelectorAll('.filter-mode-button');
  const filterLists = document.querySelectorAll('[data-filter-list]');
  const filterTabs = document.querySelectorAll('.category-tab');
  const writeupRows = document.querySelectorAll('.writeup-row');
  const emptyWriteups = document.querySelector('.empty-writeups');
  let activeMode = 'category';

  function showWriteupsFor(tab) {
    let visibleCount = 0;
    writeupRows.forEach((row) => {
      const value = activeMode === 'category' ? row.dataset.category : row.dataset.event;
      const visible = tab.dataset.value === 'all' || value === tab.dataset.value;
      row.hidden = !visible;
      if (visible) visibleCount += 1;
    });
    emptyWriteups.hidden = visibleCount > 0;
    emptyWriteups.firstElementChild.textContent = visibleCount > 0
      ? ''
      : tab.dataset.value === 'all' ? 'No writeups yet.' : `No writeups for ${tab.dataset.label} yet.`;
  }

  modeButtons.forEach((button) => {
    button.addEventListener('click', () => {
      activeMode = button.dataset.mode;
      modeButtons.forEach((item) => {
        const selected = item === button;
        item.classList.toggle('is-active', selected);
        item.setAttribute('aria-pressed', String(selected));
      });
      filterLists.forEach((list) => { list.hidden = list.dataset.filterList !== activeMode; });
      const allTab = document.querySelector(`[data-filter-list="${activeMode}"] .category-tab[data-value="all"]`);
      filterTabs.forEach((item) => {
        const selected = item === allTab;
        item.classList.toggle('is-active', selected);
        item.setAttribute('aria-pressed', String(selected));
      });
      showWriteupsFor(allTab);
    });
  });

  filterTabs.forEach((tab) => {
    tab.addEventListener('click', () => {
      if (tab.dataset.mode !== activeMode) return;
      document.querySelectorAll(`[data-filter-list="${activeMode}"] .category-tab`).forEach((item) => {
        const selected = item === tab;
        item.classList.toggle('is-active', selected);
        item.setAttribute('aria-pressed', String(selected));
      });
      showWriteupsFor(tab);
    });
  });
</script>
