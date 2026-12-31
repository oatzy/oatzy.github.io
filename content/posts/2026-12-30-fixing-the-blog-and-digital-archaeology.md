---
layout: post
title: Fixing the Blog, and doing Digital Archaeology
date: '2026-12-30T17:42:00Z'
author: Chris Oates
tags:
- biography
- AI
- myspace
modified_time: '2026-12-31T01:52:00.000+00:00'
---

[Previously](/2026/11/09/ai-who-came-to-dinner.html) on Questions Nobody Asked:

> Maybe I could get Claude to fix the blog’s MathJax rendering.
>

[\(e^{i \pi} = -1 \)] <-- Tada!

The original session expired, but Claude's response was something like: you just need to add this one line, "[that's the whole bug](https://www.youtube.com/watch?v=CQeezCdF4mk)."

[Web dev was never my area of expertise.]

Still, why stop there? 'Cause there was plenty of other stuff I wanted to fix about the blog.

So I made a list. And from that list, Claude created a plan, which you can see [here](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/PLAN.md). Note the following line: *"Post [wording](/about/#ai-disclosure) is never changed"*.

And with that, I let it do its thing.

# Surprising what a lick of paint will do

If you've visited this blog before now, the first thing you'll have noticed is the design overhaul.

Previously, the home page was basically just a long bullet-pointed list of links. Not very interesting.

My only instructions were that the home page should show the first N posts with a preview, and to keep the design minimal and use orange for link text and accents.

I assumed Claude was going to pick a pre-existing (human-designed) theme, so when it said it was going to roll its own theme, I was a little worried it was going to come out with something that screamed '[Claude slop](https://slopstrap.mikelacher.com/)'. But I think the new design is actually quite tasteful. Understated.

The only little 'surprise' was that Claude decided, on its own, to use a slightly darker shade of orange than what I had before; on the basis that the new shade is better for [accessibility](https://www.w3.org/WAI/WCAG2AA-Conformance). And I guess I can accept that.

## A Look Under the Hood

Aside from the superficial, the whole underlying technology was changed as well. 

Previously, the blog was using [Jekyll](https://jekyllrb.com/). But Jekyll is Ruby-based, and the version of Ruby on my laptop stopped working with Jekyll a while ago, so I couldn't preview posts before pushing them. Another minor annoyance was the occassional PR from '[dependabot](https://github.com/dependabot)' to bump the version of some dependency.

I got Claude to suggest alternatives, and [Hugo](https://gohugo.io/) seemed like the best of the bunch. It brought with it some neat features I was missing before - like search, and 'Related posts' which are *actually* related.

One thing of note in the flip - GitHub has [native support](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/about-github-pages-and-jekyll) for deploying Jekyll blogs. For Hugo, I needed a GitHub Actions deployment pipeline. But Claude went ahead and [wrote that](https://github.com/oatzy/oatzy.github.io/tree/master/.github/workflows) for me.

## Odds and Ends

Another thing that needed fixing was the header image. Previously, it wasn't clickable, so there was no obvious way to navigate from a post back to the home page. That was my lack of web skills biting again - I could work out well enough how to make the site *display* the header, but had no idea how to make it clickable, and lacked the motivation to figure it out.

The redesign made the header clickable, *and* added a nav bar; replacing the fold out side-menu that visitors probably never noticed. (That was where the home page link was hiding.)

The [About](/about) page already existed, but was hidden in that same side-menu, and didn't have much to say. It now include more about me, the blog's "[AI Disclosure](/about/#ai-disclosure)", license (Creative Commons), and links to my socials [to the extent that I have any].

# Finishing the Migration

The "Questions Nobody Asked" blog started in 2010, on [BlogSpot](http://oatzy.blogspot.com/).

When I got my first dev job, and got more familiar with [Markdown](https://en.wikipedia.org/wiki/Markdown), I wanted a blogging platform which would support writing posts in Markdown. On BlogSpot I'd been doing all the formatting and links and embedded images and such in raw HTML [which was a PITA], and having a full time job, it was too much of a time sink.

That's the main reason I migrated to [GitHub Pages](pages.github.com).

Migrating the posts from that old blog was straightforward enough, but they existed as HTML - they weren't converted to Markdown. But I figured, if they worked as HTML, then why interfere with them.

On top of that, links between posts and embedded images still pointed to the versions hosted on BlogSpot. So if the old blog ever went away - e.g. if Google decided it [wasn't worth maintaining](https://killedbygoogle.com/) - then that would all break on the new blog.

So two tasks - (1) convert the HTML posts to Markdown, (2) capture and re-host the images.

Admittedly, this work was all pretty mechanical, and didn't really require AI. 

Conversion was done with [a script](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/scripts/blogger_to_md.py) that used [Pandoc](https://pandoc.org/), and images were captured with another [script](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/scripts/fetch_blogger_images.py). I guess the main benefit was not having to write those scripts myself, and ‘intelligently’ [verifying](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/phase3-notes.md#verification-2026-11-14) the conversion of the over 100 posts. [I did, [spot check](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/phase3-notes.md#spot-check-list-for-chris) some pages with my own two eyes.]

## Picking up what was Dropboxed

Before I learned about git and GitHub, whenever I wanted to share a script or such, I would put it in a shared folder in my Dropbox.

Over these 15 years, Dropbox has changed how share links work a couple of times, so that all those links were functionally dead. But all the files are still there in Dropbox, right where I left them.

Well, now was the perfect time to get them into GitHub.

The repo is called "[Question Nobody Asked](https://github.com/oatzy/question-nobody-asked)" (singular) because I did a typo, and changing it now would be too much of a pain. (Yes, I know, I could make Claude do it).

Anyway, all the old scripts are there, one folder per post. And, going forward, any scripts for new blogs will go into the same place (unless they're significant enough to need their [own repo](https://github.com/oatzy/recipe-optimiser)).

['Interesting' looking back at [scripts](https://github.com/oatzy/question-nobody-asked/blob/main/model-cafe/cafe-model.py) from before I was a professional software developer :P]

## Flash Dance

This blog has been going for so long that a couple of posts had embedded YouTube videos that used [Flash player](https://en.wikipedia.org/wiki/Adobe_Flash_Player)(!)

Flash player, which is long since [extinct](https://en.wikipedia.org/wiki/Adobe_Flash_Player#End_of_life).

Fixing the YouTube videos was an easy enough swap, though in some cases the actual videos were no longer available on YouTube (more on that later).

But the other thing this turned up was some embedded SoundCloud players in [Fibonacci's Rainstorm](/2011/06/25/fibonaccis-rainstorm.html).

I'd forgotten I even had a [SoundCloud account](https://soundcloud.com/oatzy). But one password recovery later, and there it was. And there it still is. I replaced the embedded Flash players with plain links, so readers can once again hear what the [Collatz conjecture](https://en.wikipedia.org/wiki/Collatz_conjecture) [sounds like](https://soundcloud.com/oatzy/collatz-12).

## Beyond MathJax

When I started the blog, I didn't know [LaTeX](https://en.wikipedia.org/wiki/LaTeX); like, I didn't even know it existed. So when a post needed an equation, I made it in MS Word equation editor [or something like that], then took a screenshot and embedded an image in the post.

After learning LaTeX, but before I learned about [MathJax](https://en.wikipedia.org/wiki/MathJax), I started generating the equations with `MathB.in` *[defunct]*, but still screenshotted and embedded them as images.

So I had this idea that maybe Claude could use OCR or something to convert the images to LaTeX, which the fixed MathJax could directly render.

As it turned out, [Claude didn't need OCR](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/phase7-notes.md) - it could just 'read' the images itself to generate the LaTeX.

This was the most time- and token-intensive task, but only used about 30% of my 5 hour limit to convert 136 images. After the conversion, it generated a [page](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/phase7-review.html) with the original image next to the rendered MathJax for me to review, and the results were 100% correct. 

Which is pretty cool.

# Internet Graveyard

As you can imagine, a lot of websites have died over the last 15 years. Which means a lot of dead links.

For the first pass, Claude used [Lychee](https://github.com/lycheeverse/lychee) to identify [dead links](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/phase4-notes.md#d-dead-link-report-dead-linkstsv-nothing-applied), and where possible replaced them with a [Web Archive](https://web.archive.org/) (Wayback Machine) link from as close to the blog publish date as possible.

For links that didn't have an Archive equivalent, I had to go through by hand and decide what to do with them. In a couple of cases it was easy, like a link to a movie trailer on YouTube, which could be replaced to a different upload of the same trailer; or alternatively, to the IMDB page for that movie.

In some places, my only option was to remove the link, and mark it as *[defunct]* (or similar). One particular example was an IBM-backed service called [ManyEyes](https://www.ibm.com/support/pages/many-eyes-and-visualization-data), which provided online data visualisation tools. That no longer exists. Luckily, I captured screenshots of most of the [visualisations](/2010/09/07/some-random-infographics.html), and the only thing that was lost was the interactive versions that were hosted on ManyEyes.

An interesting one I came across was a site called `Wordle.net`, which generated [word clouds](https://en.wikipedia.org/wiki/Tag_cloud). That URL now goes to a site that appears to be typo-squatting the now-more-famous [word game](https://en.wikipedia.org/wiki/Wordle).

# Down the Rabbit Hole

As I was fixing dead links, I came across a couple that pointed to my old [MySpace](https://en.wikipedia.org/wiki/Myspace) blog. And that thing is *long* gone... 

Or is it?

See, I'm a bit of a digital pack-rat. When I left MySpace I made a point of saving a copy of that blog [in `.odt` format of all things]. And that backup has sat in a Dropbox folder ever since. 

I was originally thinking about hosting just the specific posts referenced, somewhere on the blog, so that the links would have something to point to.

Then I thought - why not just re-host [the whole damn thing](/philosophicalsheep)?

Well… Given it's a blog I wrote when I was roughly 18 years old, maybe it's not the best idea to put that stuff back online for the whole world to see? Not that there's anything 'problematic' in there [as far as I know]. But more so, it's just likely to be a bit embarrassing. 

[There's [one post](/philosophicalsheep/2007/08/#to-the-best-of-my-recollection) that's a detailed account of a time I got really drunk]

But what can I say, nostalgia's a hell of a drug.

## MySpace Museum

I was a prolific blogger back in 2007.

The blog started just before my A-level final exams, and ran through the summer and the start of my time at University. It was an eventful, transitional phase of my life. And I narrated it all across 277 posts.

Since there were so many posts, most of them quite short, it didn't make sense to have one page per post. On the other hand, it's too much text for a single page. So the compromise was to group them into one page per month. Again, using a [script](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/scripts/myspace_to_md.py) with Pandoc for the conversion.

Even so, I didn't want them in the main archive list - they are quite different from the posts written since 2010, both in terms of content and tone. So they’re treated more like an Easter egg.

[Though, if you're reading this post, not a very well hidden Easter egg...]

The URL for that section of the blog is based on the MySpace blog's URL, and the ugly header image is the exact one from back then [because, yes, that was in Dropbox too].

The posts are kept (largely) as originally posted, including all the weird line-breaks, and spelling mistakes and typos. The only changes I made were to dead links (see below).

Interestingly, MySpace had wrapped external links in `msplinks.com`, and Claude went ahead and [decoded them](https://github.com/oatzy/oatzy.github.io/blob/master/_migration/scripts/myspace_to_md.py#L70) without my having to ask.

Some posts even include comments from readers (i.e. friends and family). Though, sadly, the backup doesn't seem to have captured all of them. Not sure why.

## Website Genealogy

Given how many links were dead since 2010, it's perhaps not surprising that even more are dead since 2006. 

No, in this case, what's **more** surprising is what *is* still online. Claude went through the same scan and update-to-archive where possible, but this time around, there was a lot more missing.

Sadly, I didn't capture my friend's blogs as well as my own, so there are quite a few links to content (and conversations) which are lost forever.

On the other hand, one particular surprise was (a) being reminded about my [Angelfire](https://en.wikipedia.org/wiki/Angelfire) site from ~2005 — `angelfire.com/goth2/oatzy` — and (b) learning that it's [still viewable](https://web.archive.org/web/20190808171350/http://www.angelfire.com/goth2/oatzy/index.htm) via the Internet Archive!

The name 'Webfiddler' sounds a bit dubious, in retrospect. At the time, I did a couple of parody websites, which amounted to downloading e.g. the google home page, and 'fiddling with' (tweaking) the HTML.

Sadly, the archive doesn't go all the way back to the very first version of my Angelfire website — the first site I ever put on the internet — whose design was yellow Comic Sans on a red background.

In addition to the MySpace blog itself, I had a couple of concurrent BlogSpot blogs. One was my '[at uni](/philosophicalsheep/2007/08/#exam-results)' blog, which lasted 5 posts before I switched back to MySpace (it wasn't getting the same engagement). The posts from that blog have been threaded, chronologically, amonst the MySpace posts.

Likewise, for a "Blog Scraps" blog, where I hosted a couple of posts that I drafted but never posted on MySpace blog. There was also [a post](/philosophicalsheep/2009/07/#almost-as-random-as-trying-to-play-funky-town) from a single attempt at reviving the MySpace blog on Facebook, and an [attempt](/philosophicalsheep/2010/07/#hes-ba-aack) to do the same on Twitter, via ‘twitlonger’ *[defunct]*

One interesting thing to be reminded of was that I created the old [oatzy.blogspot.com](http://oatzy.blogspot.com/) back in [2008](/philosophicalsheep/2008/11/#holy-sh-t-a-black-president) (along with others), mostly to claim my username. There it sat, unused, until 2010.

The only real hole in my blogging history is the MSN Spaces blog, mentioned [here](/2025/07/28/questions-nobody-asked.html), which pre-dates MySpace. Dropbox has what appears to be a draft of that post, but it seems to be incomplete. I [posted it](/philosophicalsheep/2006/10/#how-to-weigh-the-sun), regardless.

## Questionable Hosting Decisions and Lost Media

In school, I did a '[Young Enterprise](http://www.young-enterprise.org.uk/)' thing, which involved creating a website: `purpleoranges.co.uk`

After the Young Enterprise ended, I still 'owned' the website for a while, and apparently used it to host some files. Those are long gone.

Later, I had a [GeoCities](https://en.wikipedia.org/wiki/GeoCities): `geocities.com/kryz.oatz`. That's also long gone, and doesn't appear to be captured in any of the 'online' GeoCities archives (Wayback, OoCities, Restorativland).

On the other hand, I was oddly surprised to learn that [Flickr](https://www.flickr.com/) is still online, and still [hosting my photos](https://www.flickr.com/photos/oatzy/) from 20 years ago. Later on, I started hosting photos on MySpace itself. Not sure why I didn't do that from the start, but I guess it's a good thing that I didn't.

Then there was the two episodes of a podcast I made. Yeah, really.

So get this, the files were hosted on [RapidShare](https://en.wikipedia.org/wiki/RapidShare), and mirrored on [Megaupload](https://en.wikipedia.org/wiki/Megaupload). Both those services are now dead.

But. Remember when I said I'm a digital pack-rat?

Against my better judgement, I’ve uploaded [those podcast episodes](https://soundcloud.com/oatzy/sets/myspace) to the previously mentioned SoundCloud for your listening ~~cringe~~ pleasure. The original versions were padded out with copyrighted music, which I had to strip; the first upload attempt got flagged for including [a track from Pirates of the Caribbean](https://open.spotify.com/track/08QaHlMPWuO5PUxjl61bXn?si=6600658345144a0e).

Sadly, I didn't backup *all* of my files to Dropbox. Which brings us to...

## Scavenger Hunt

As we approac**h**ed our A-level exams, I wrote a post [proposing a scavenger hunt](/philosophicalsheep/2007/05/#scavenging-out-fun).

I forget why. Maybe it was to distract from the exams. Maybe it was inspir**e**d by "[the show with zefrank](https://en.wikipedia.org/wiki/The_show_with_zefrank)" [a lot of the MySpace blog was].

In any case, people seemed to like the idea, and so I wrote up a proper item list, with points. And people actua**l**ly played - and [took it seriously](/philosophicalsheep/2007/05/#scavenger-hunt-update).

But here's the thing: since it was orchestrated through my b**l**og, I wanted found items to be recorded online, so that the blog could link to them. The scavenger hunt MySpace group ("Wath Scavs") and GeoCities page were gone, sadly.

But the Flickr ph**o**tos [aren't gone](http://www.flickr.com/photos/wathscavs/).

The YouTube videos seemed to have disappeared... until I realised YouTube had just changed the URL fo**r**mat for profile pages. Low and [behold](https://www.youtube.com/@wathscavs).

But there was something important missing - the list itself. The list PDF had been hosted on the "Wath Scavs" GeoCities, which was gone. Claude made a good att**e**mpt at finding an archived copy, but to no avail.

Before GeoCities went offline, someone captured the whole (?) thing, and made it available as a [torrent of about 650 GB](https://en.wikipedia.org/wiki/GeoCities#Archiving_efforts). And I was so crestf**a**llen at the possible loss of the list, that I considered checking it for my files. I even thought about digging my old laptop out of the back of the wardrobe to see if I could find a copy on the hard drive (assuming it would even spin up).

Then a thought crossed my mind. Because, when people were playing, they had paper print-outs of the list; and there was a good chance that I had a paper copy too, at some point. But if I did indeed have a copy back then, what were the o**d**ds of me still having it almost *20 years later*?

That, dear reader, is a [silly question](/2024/06/06/every-film-i-ever-saw.html#ticket-stubs).

And when I tell you, the fe**e**ling of utter joy when I found it..!

All that was left was to (re)digitise it. And given how well Claude has converted the equation images, I figured I could just takes some photos of the paper list and get Claude to recreate the PDF. Which [it did](/files/myspace/scavenger_hunt_list.pdf), matching the font, and fo**r**matting, and typos.

Admittedly, the list won't be that interesting to you, unless you went to school with me back then (it's full of inside jokes and references). But recovering it after all these years meant the world to me - because it's a relic of a particular time and place, and of the people I shared it with.

Over the following summer, I tried to recapture the magic with '[NetScavs](/philosophicalsheep/2007/06/#scavenger-hunt-goes-virtual)', which I think was also inspired by reading [The Code Book](https://en.wikipedia.org/wiki/The_Code_Book) by Simon Singh (lots of cryptography). It didn't get quite the same engagement. But it involved scattering some clues around the internet, including this one that's still on [my user 'Talk' page](https://en.wikipedia.org/wiki/User_talk:Oatzy) on Wikipedia.

# Automate the boring stuff

I know this is all pretty small potatoes compared to what some people are doing with AI. 

But I'm pretty impressed/pleased with the results. I guess you could say this approach to AI is more as a tool for 'intelligent' automation, rather than unsupervised, one-shot, "go fix the world while I'm asleep".

All AI-driven work was done with Claude Opus 5.5, and Claude's various scripts, notes, and ephemera are viewable [here](https://github.com/oatzy/oatzy.github.io/tree/master/_migration).

# Many Happy Returns

The MySpace blog started in 2006. That makes it roughly the 20th anniversary of that blog, and roughly 20 years that I've been writing nonsense on the internet.

It took me a good while to fix all the dead links. Not just because there are so many, but in some cases I needed to read the post to get the context. Then I got caught in the nostalgia quicksand, and lost hours to just reading, and realising how much of my life I've forgotten.

And as I was writing this post, adding loads of new links, I couldn't help wondering how many of them will be dead too in a decade's time [or sooner!].

If nothing else, this whole experience has taught me how ephemeral the internet really is. It makes you appreciate projects like the Internet Archive, and the value of keeping your own backups. I'm definitely considering capturing all the MySpace-era media from Flickr and YouTube before they can disappear too.


Chris.

[... is having a nostalgia-fuelled existential crisis.]

----------------

Now playing: [MySpace - Now playing](https://open.spotify.com/playlist/42YBZ9NASnEJiZh2CKGJMy)
