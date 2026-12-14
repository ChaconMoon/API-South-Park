![Header](/blog/images/The_L_Update_EN.webp){.header_image}
# The Leslie Update {.blog_entry_title}

This is probably the update that took me the least amount of time to put together: just one day. Thanks to AI, I managed to automate roughly 80% or 90% of the web scraping work, leaving me to simply review the records (all of them verified). I have to say that the trickiest part was handling families, since it still struggles to understand that a character can have family members, so I did that part by hand. It also missed one of our rules—fictional characters from other real-world franchises who appear in the show count as guest stars—so I had to handle that manually as well. Even so, I can confirm the scraping works accurately and I'll keep using it from now on to gather character data. After more than 1,000 characters, I think I deserve a little break; that way I can focus on planning and improving the endpoints, the UI, and finally making the API feel like a truly serious project.
{.blog_intro}

## Added to the API {.blog_title}

### New Characters & Families {.blog_subtitle}

- Added **55** new characters, from [Lady Gaga (/api/characters/1056)](/api/characters/1056) to [Luke Skywalker (/api/characters/1109)](/api/characters/1109), plus [Airport Girl ("Mysterion Rises") (/api/characters/1110)](/api/characters/1110).
- Added **6** new families: [The Meyers (/api/families/93)](/api/families/93), [The Cotners (/api/families/94)](/api/families/94), [The Triscottis (/api/families/95)](/api/families/95), [The Griffins (/api/families/96)](/api/families/96), [The Paxtons (/api/families/97)](/api/families/97), and [Skywalker-Solo Family (/api/families/98)](/api/families/98).
- **Note:** [Laughing Baby (/api/characters/1065)](/api/characters/1065) is set to age `2` (matching their in-show appearance).
- **Note:** [Skywalker-Solo Family (/api/families/98)](/api/families/98) temporarily uses `No_Family_Placeholder.png` because **Kylo Ren** and **Luke Skywalker** do not appear together in the show.
- **Note:** [The Cotners (/api/families/94)](/api/families/94), [The Triscottis (/api/families/95)](/api/families/95), and [The Paxtons (/api/families/97)](/api/families/97) will have their remaining relatives linked in the upcoming **M Update**.

## Bug Fixes {.blog_title}

- Fixed an issue in the index website's Episodes iframe where episode images could be cut off in production before images finished loading.

## Farewell {.blog_title}

This update was straightforward, but it showed me just how powerful AI-assisted scraping can be—even I'm surprised at how well I set it up. Now comes the massive one, the M Update: every character named Mr. (someone) or Mrs. (someone), which makes up the vast majority of the adults in the show. That's why I was dreading reaching this point, though I think I'll be able to scrape them fairly easily—even if reviewing a hundred-something records is going to be a brutal task. Fair warning.

All in all, I feel really motivated to keep working on this, push it forward, and unlock its full potential. I can confidently say I have, by far, the largest South Park API on the internet, and it will only keep getting better. I think I'm already halfway to version 1.0, though I'm still not completely sure how I'll host the API long-term; I have a few ideas, and for now Railway handles it easily, though getting it running on Vercel would be awesome.

See you in the M Update (Misters and Misses).
