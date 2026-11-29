---
tags:
  - "#utility"
created: 2026-11-29
---

# Advanced Multi Column

Markers are hidden comments: without the plugin the content just reads top to bottom.
Every column starts with `col-break`, including the first one. Columns stack below each other on phones (< 480px).
Right-click in a note or use the command palette ("Insert 2 columns" …) to insert layouts.

`%% col-start %%`
`%% col-break %%`
`Column 1`
`%% col-break %%`
`Column 2`
`%% col-end %%`

%% col-start %%
%% col-break %%
Column 1
%% col-break %%
Column 2
%% col-end %%

## Widths
Number = percent. If the total is over 100, all columns become equal.

`%% col-break:30 %%`
`%% col-break:70 %%`

%% col-start %%
%% col-break:30 %%
Sidebar 30
%% col-break:70 %%
Main content 70
%% col-end %%

## Colors and borders
`b:` background · `sb:1` show border · `bc:` border color · `t:` text color

`%% col-break:b:blue-soft,sb:1,bc:blue %%`

%% col-start %%
%% col-break:b:blue-soft,sb:1,bc:blue %%
blue-soft
%% col-break:b:green-soft,sb:1,bc:green %%
green-soft
%% col-break:b:yellow-soft,sb:1,bc:yellow %%
yellow-soft
%% col-break:b:red-soft,sb:1,bc:red %%
red-soft
%% col-end %%

%% col-start %%
%% col-break:b:orange-soft,sb:1,bc:orange %%
orange-soft
%% col-break:b:cyan-soft,sb:1,bc:cyan %%
cyan-soft
%% col-break:b:pink-soft,sb:1,bc:pink %%
pink-soft
%% col-break:b:accent-soft,sb:1,bc:accent %%
accent-soft
%% col-end %%

%% col-start %%
%% col-break:b:primary,sb:1,bc:gray %%
primary
%% col-break:b:secondary,sb:1,bc:muted %%
secondary
%% col-break:b:alt,sb:1,bc:text %%
alt
%% col-break:sb:1,bc:accent,t:accent %%
text color `t:accent`
%% col-end %%

- **Backgrounds** `transparent` `primary` `secondary` `alt` `accent-soft` `red-soft` `orange-soft` `yellow-soft` `green-soft` `cyan-soft` `blue-soft` `pink-soft`
- **Border / text colors** `gray` `accent` `muted` `text` `secondary` `red` `orange` `yellow` `green` `cyan` `blue` `pink`

## Stacked boxes
`stk:1` stacks consecutive columns on top of each other.

`%% col-break:40,stk:1,sb:1 %%`
`%% col-break:stk:1,sb:1 %%`
`%% col-break:60,sb:1 %%`

%% col-start %%
%% col-break:40,stk:1,sb:1 %%
Stacked 1
%% col-break:stk:1,sb:1 %%
Stacked 2
%% col-break:60,sb:1 %%
Wide column
%% col-end %%

## Nested columns
A whole `col-start … col-end` block can sit inside a column.

%% col-start %%
%% col-break:40,sb:1 %%
Outer column
%% col-break:60,sb:1 %%
Inner layout:
%% col-start %%
%% col-break:b:green-soft %%
Child 1
%% col-break:b:blue-soft %%
Child 2
%% col-end %%
%% col-end %%

## Works inside columns
%% col-start %%
%% col-break:sb:1 %%
### Heading
- [ ] Checkbox
- Bullet
%% col-break:sb:1 %%
> [!tip] Callout
> Callouts, tables, embeds, links

[[Markdown Cheatsheet]]
%% col-end %%
