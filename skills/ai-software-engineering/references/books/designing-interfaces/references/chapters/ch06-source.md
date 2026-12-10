# Mobile Interfaces

<!-- PDF_PAGE: 315 -->

# PDF p. 315

1 The Mobile Economy Report, GSM Association, 2018

Chapter 6
Mobile Interfaces

Look around on any city street, and you will see people with their heads hunched
down looking at their mobile devices. The world is full of iPhones, Android phones,
and other smartphones and tablet computers. There are entire countries where peo‐
ple reach the internet primarily through their phones. By 2025, five billion people are
projected to be mobile internet users worldwide.1 It is likely the users of your product
will primarily interact with your product via a mobile device. Designing for mobile is
not just good design practice or a practical business concern, it’s common sense.

It stands to reason that mobile devices have become an indispensable part of daily
life. A cell phone is not simply a phone or means to connect to the internet; it has
become a primary gateway to communication, commerce, entertainment, transporta‐
tion, and navigating one’s way. Smartphones and tablets in particular also have the
benefit of direct manipulation—being able to touch the object you want to select or
edit—which makes mobile interfaces easy and intuitive to learn.

Simply making a compact version of your website is no longer the way design is done,
and a mobile-first (designing for the mobile experience prior to designing for a fuller
featured web experience) or responsive-design (designing for a web experience that
can gracefully scale to fit different screen sizes) approach is adopted by companies
who want to ensure their digital products can scale for the future.

The world of mobile experience is vast and spans from mobile web to native mobile
applications (apps). Some products will want to supply all of their functionality via
the mobile site, but all of it would be tailored to the small screen and other mobile
constraints. Many people view the internet exclusively through their mobile device,

295

<!-- PDF_PAGE: 316 -->

# PDF p. 316

and they’ll want all of your site’s features. You might choose to do two separate and
parallel designs, one for mobile and one for the desktop.

If you create tools and applications for large screens, instead of websites, this chapter
might not apply to you at all. You and your organization might want to evaluate
whether your tools (or some subset thereof) could be re-created as apps on mobile
devices and still be useful. Know your users—understand their needs, tasks, and con‐
texts of use.

Each have their pros and cons and depending on the richness of the experience you
need to deliver you will likely be designing for a desktop (web), mobile-web, and
mobile-native application. Creating mobile apps is a nontrivial investment, but it
might be worth it.

Some of these users will see your sites through browsers that are small, slow, quirky,
and difficult to interact with. They will use your sites in environmental conditions—
and mindsets—that are entirely different from what they would experience if they
were sitting quietly at a comfortable desk, in front of a large screen.

In this chapter, we won’t go into the technical details of platform detection and how
to present the correct design for the user’s situation (e.g., different CSS stylesheets)—
but the knowledge is out there and fairly easy to find. A relatively small investment of
knowledge, design work, and time can go a long way toward improving the mobile
experience of the sites you design.

The Challenges and Opportunities of Mobile Design

When you design for a mobile platform, you face challenges that you don’t encounter 
when your user can be presumed to be viewing a large screen and using a keyboard:

Tiny Screen Sizes

Mobile devices just don’t offer much space to present information or choices. Sadly,
you don’t have the luxury of sidebars, long header menus, big images that don’t do
anything, or long lists of links. You need to strip your design down to its essence—
take away all the extra stuff you can. Leave the most important functions on the front
screen and either discard the rest or bury them deeper in the site.

Variable Screen Widths

It’s difficult to make a design that works well on screens that are 360 pixels wide and
640 pixels wide. Scrolling down a mobile screen isn’t terribly onerous (which is why
width gets special mention, not height), but the design needs to use the available
screen width intelligently. Some sites end up creating different versions—with

296 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_PAGE: 317 -->

# PDF p. 317

2 Material.IO Accessibility Guidelines

3 Apple Developer Human Interface Guidelines

different logo graphics, different navigation options, and so on—for the smallest key‐
pad devices, and another for the iPhone-size class of touch devices.

Touch Screens

Most mobile web and app access comes from devices with touch screens. Keypad
devices obviously should be served, too, because they constitute the majority of exist‐
ing mobile devices, but you might want to bias the design toward the touch-screen
experience. Links on keypad devices can be navigated with keys fairly easily, as long
as you follow good design principles (restricted content, linearized layout, etc.).

It’s difficult to touch small targets accurately with fingers. Make your links and but‐
tons large enough to easily touch; at a minimum, make important targets at least 48 ×
48 dp (9 mm) for Android devices2 and 44pt × 44pt for Apple iOS3 on each side, and
put space between them. This reduces the available space for other content, of course.

Difficulty of Typing Text

No one likes typing text on a touch screen or keypad. You should design interaction
paths through your site or tool in such a way that typing is unnecessary or very limi‐
ted. Use “Auto Completion” (functionality that predicts the next letter a user is going
to type to save the user keystrokes) in text fields whenever possible, for instance, and
prefill form fields whenever you can do so reliably. Remember that numbers are
much easier than text in some contexts, however.

Challenging Physical Environments

People use their phones and other devices in all kinds of places: outside in the bright
sun, in dark theaters, in conference rooms, cars, buses, trains, planes, stores, bath‐
rooms, and in bed. Think about the ambient light differences, to begin with—tasteful
gray text on a gray background might not work so well in direct sun. Think also
about ambient noise differences: assume that some users won’t hear the device at all,
and that others might find sudden noises jarring and inappropriate.

Finally, think about motion. Tiny text is difficult to read when the device (or the user)
is moving around. And a tiny hit target on a touch-screen device will be challenging
to use under the best of circumstances, but it can be nearly impossible on a rocking
and jolting bus. Again, design for “fat fingers,” and design so that mistakes are easily
corrected.

The Challenges and Opportunities of Mobile Design 
| 
297

<!-- PDF_PAGE: 318 -->

# PDF p. 318

Location Awareness

Mobiles are on the go with their users. This also means that these devices are able to
locate exactly where they are being used. This makes it possible to design for scenar‐
ios in which information specific to the location can be served up and paired with the
local data. Systems can even infer what situations the user might be in to better antici‐
pate their needs.

Social Influences and Limited Attention

Most of the time, mobile users won’t spend lots of time and attention on your site or
app. They’ll be looking at your design while doing other things—walking, riding in a
vehicle, talking with other people, sitting in a meeting, or—but most preferably not—
driving. Occasionally a mobile user will focus their full attention on the device, such
as when playing a game, but they won’t do it as often as someone sitting at a keyboard
will. Therefore, design for distracted users: make the task sequences easy, quick, and
reentrant. And make everything self-explanatory.

Another assumption you can make is that lots of mobile users will be engaging in
conversations or other social situations. They might pass around the device to show
people something on the screen. They might have people looking over their shoulder.
They might need to suddenly turn off the sound if it’s not socially acceptable to have a
noisy device—or they may turn it up to let others hear something. Does your design
behave well in these situations? Can it support graceful social interaction?

How to Approach a Mobile Design

If you’re simply trying to take a site’s usual content and cram it into a 360 × 640 win‐
dow, stop. Take a big step back and look at the whole picture.

1. What Do Users in a Mobile Context Actually Need?

A person who is out and about with a mobile device might want to use your site (or
app) only in particular ways; they won’t have the same range of needs that a user of
the full site will have. Design for use contexts such as these:

• “I need to know this fact right now, quickly.”

• “I have a few minutes to spare, so entertain me.”

• “Connect me socially.”

• “If there’s something I need to know right now, tell me.”

• “What’s relevant to the place I’m in right now?”

298 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_PAGE: 319 -->

# PDF p. 319

2. Strip the Site or App Down to Its Essence

Don’t be afraid to take away all that other stuff—the extra content, eye-catching fea‐
tures, sidebars, pull quotes, ads, images, site maps, social links, and so on. Focus
tightly on the few tasks that mobile users will need from your site, use minimal
branding, and chuck the rest.

In fact, make sure that even on the home screen (for a website) or the first working
screen of an app, relevant content appears high on the screen. That means getting rid
of the “layer cake effect” of logos, ads, tabs, and headers that stack up on the screen.
See Figure 6-1 for an example of a poor mobile design; the only piece of content that
a user really cares about is the score at the bottom of the screen. (If the user were to
rotate the phone sideways, the score wouldn’t even be visible “above the fold.”)

Figure 6-1. An example of poor mobile design in which the only information the user cares
about is at the bottom

Having reduced the site to its minimal form, you should then make sure that a user
who really needs the full nonmobile site can get it. Put a link to the full site in an
obvious place. Remember that many of the world’s population can access the web
only through their phones, so you can’t count on them just going to the full site on
their large screen—they might not have one, let alone that device being connected to
the internet.

How to Approach a Mobile Design 
| 
299

<!-- PDF_VISUAL: p0319-01 -->

NBA Mobile on an early phone places site chrome, a Playoffs banner, a search ad and NBA / D-League / WNBA tabs above Game Center. The bottom scoreboard shows May 15–17 access and a final BOS 92, ORL 88 score.

[Original crop no Drive](https://drive.google.com/file/d/1Ns7MpssUgiY6J4eNCDoQt0loqrMpAHUV/view?usp=drivesdk) `Imagens/designing-interfaces/p0319-01.png`

<!-- PDF_PAGE: 320 -->

# PDF p. 320

Alternatively, you might create the two “separate and parallel” designs mentioned ear‐
lier, in which all of the site’s functions and information are presented in the mobile
site (meaning the user never needs to go to the full nonmobile site). You might still
need to strip down the home screen or main screen. Instead of having a flat and
broad navigational hierarchy in which the home screen has a zillion links directly to
other screens, you might need to reorganize the site so that the hierarchy is somewhat
narrower and deeper. This lets you put fewer options on the home screen, which
means less clutter on a small screen. (Of course, you’ll need to balance that against
the time it takes for a user to jump from screen to screen.)

3. If You Can, Use the Device’s Hardware

Mobile devices offer wonderful features that you don’t get on the desktop. Location,
camera, voice integration, gestural input, haptic feedback such as bumps and vibra‐
tions, and other features can be available to you. Some devices multitask so that your
app can be running in the background while the user is doing other things; can you
use that?

4. Linearize Your Content

This goes back to the width problem. Many devices simply don’t give you enough pix‐
els in the width dimension to do any interesting side-by-side layouts. Instead of forc‐
ing the issue, just accept that one way or another, your content will end up being laid
out vertically. Order the mobile site’s content so that it “reads well” when laid out this
way. See the Vertical Stack pattern later in this chapter.

5. Optimize the Most Common Interaction Sequences

After you’ve decided which tasks your typical mobile users will want to perform, and
you’ve narrowed down the site to only the most relevant content, try to make those
tasks as easy as possible by following these heuristics:

• Eliminate typing, or reduce it to as few characters as possible.

• Use as few screen loads as possible, and don’t inflate screens with unnecessary
bytes. Download times can be very slow; most parts of the world are still outside
the reach of high-bandwidth wireless internet facilities.

• Reduce scrolling and sideways dragging, except where it eliminates screen loads
and typing. In other words, prefer one long vertical screen to many small screens
if you need to present a lot of content.

• Reduce the number of taps it takes for a user to reach the desired information or
accomplish a task. Tapping large hit targets—or using hardware buttons—is bet‐
ter than typing by a long shot, but try to reduce them anyway.

300 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_PAGE: 321 -->

# PDF p. 321

Some Worthy Examples

Here are some mobile versions of home screens that manage to meet most of the
design constraints listed in the preceding section while retaining the branding and
personality of each site. In some of these examples, I show the mobile web (internet)
version and the mobile app version for comparison.

Lugg (Figure 6-2) is an on-demand moving service. Its mobile web and mobile app
both follow good mobile design practices. Lugg focuses on the main task point of its
service and have big touch targets for text inputs and buttons and a clear call to
action. All the most important information is easily seen at a glance.

Figure 6-2. Lugg’s Mobile Web and Native iOS App

How to Approach a Mobile Design 
| 
301

<!-- PDF_VISUAL: p0321-01 -->

Lugg mobile website says Move anything with the push of a button and moves directly to Pickup address, Destination and Get estimate. The native app shows an interactive street map, a location marker, a selected Sacramento Street result and a bottom Continue button.

[Original crop no Drive](https://drive.google.com/file/d/1MN4RkwQvMuW6S8waSUP4S8gt_gciMPOT/view?usp=drivesdk) `Imagens/designing-interfaces/p0321-01.png`

<!-- PDF_PAGE: 322 -->

# PDF p. 322

Booking.com is a travel booking site that books hotels, flights, and rental cars, so it
stands to reason that both its mobile web and native-mobile app home screens are
100% focused on getting the visitor to engage in a destination search as it s first and
default experience (Figure 6-3). Booking.com also takes advantage of the geolocation
data available on smartphones and incorporates this into the experience.

Figure 6-3. Booking.com mobile website and native-iOS app

302 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0322-01 -->

Booking.com web view asks Ready to be a Booker, Aynne?, shows Around current location, check-in and check-out June 26–27, 2019 and separate Adults 2, Children 0 and Rooms 1 fields. The app uses Welcome back, a single Enter destination group, April 12–13 date range, 1 room / 2 adults / 0 children, a blue Search action and bottom tabs.

[Original crop no Drive](https://drive.google.com/file/d/15bNb6hXDl7agZHudfkdDQwZpJJ3IvgqK/view?usp=drivesdk) `Imagens/designing-interfaces/p0322-01.png`

<!-- PDF_PAGE: 323 -->

# PDF p. 323

The New York Times crossword puzzle (Figure 6-4, left) gets high marks for being
optimized for the limitations and opportunities afforded by its mobile form factor.
When the user taps the first space to enter a letter, the entire row highlights and the
clue appears in the blue highlighted area above the keypad. This is an excellent visual
affordance that saves keystrokes and simplifies what otherwise would have been a
very complex interaction.

NPR’s One App (Figure 6-4, right) shows an excellent example of streamlining func‐
tionality with its pared-down mobile user interface. It uses location-based data to
show the closest station and displays single, large “play” button.

Figure 6-4. The New York Times crossword puzzle on a native-iOS mobile app and the
NPR One app

How to Approach a Mobile Design 
| 
303

<!-- PDF_VISUAL: p0323-01 -->

The NYT crossword highlights a letter cell in yellow and the rest of the active row in blue. Goodness gracious! appears with navigation arrows directly above the keyboard. NPR One’s Listen screen centers KQED, lets the user set a different station and uses a large blue play control and skip.

[Original crop no Drive](https://drive.google.com/file/d/1wTAWzTDFNY1GRBiK7VoQRQ1FF9gHrKmj/view?usp=drivesdk) `Imagens/designing-interfaces/p0323-01.png`

<!-- PDF_PAGE: 324 -->

# PDF p. 324

Gratuity (Figure 6-5, left) is a tip calculator that gracefully places all the features on
one screen and has buttons with ample touch targets.

Music Memos (Figure 6-5, right) allows a user to create a quick recording. The app is
pared down to highlight the main functionality and offers a graceful animation to
indicate the recording is taking place.

Figure 6-5. Gratuity and Music Memos

304 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0324-01 -->

Gratuity fits bill amount, Dining/Bar/Delivery, three service faces, tip percentage, people count, and total on one turquoise screen. Music Memos shows a central pulsing target with Tap the circle to start recording and an AUTO mode that starts recording when music is detected.

[Original crop no Drive](https://drive.google.com/file/d/18U0eixqIgp09N_ZuoURiBsvn0CLAMd80/view?usp=drivesdk) `Imagens/designing-interfaces/p0324-01.png`

<!-- PDF_PAGE: 325 -->

# PDF p. 325

The Patterns

In the introduction, we talked about the need to structure content in a vertical col‐
umn for maximum flexibility. The Vertical Stack pattern goes into more detail.

A mobile application needs a way to show its top-level navigational structure. A per‐
sistent toolbar across the top or bottom of each app screen is one standard way to
organize a mobile interface; tabs and full-screen menus are two other common ways.
Less obvious, yet worth mentioning, are the Filmstrip and Touch Tools patterns.

Mobile web screens often use the Bottom Navigation pattern for their global menus,
preferring to use valuable top-of-screen space for more immediately relevant content.

Lists are everywhere in the mobile world—lists of apps, pictures, messages, contacts,
actions, settings, everything! Both web screens and applications should present well-
designed lists that look good and are usable. Ordinary text lists are often adequate,
and Carousel and Thumbnail Grid work beautifully in mobile designs. (See Chapter 7
for those patterns and more discussion of list design.) Sometimes, an Infinite List
suits the needs of mobile designs. Following are the other patterns we look at in this
chapter:

• Collections and Cards

• Infinite List

• Generous Borders

• Loading or Progress Indicators

• Richly Connected Apps

The Patterns 
| 
305

<!-- PDF_PAGE: 326 -->

# PDF p. 326

Vertical Stack

What

Order the mobile screen’s content in a vertical column, as shown in Figure 6-6, with
little or no use of side-by-side elements. Text elements line-wrap, and the screen
scrolls down past the bottom of most device screens.

Figure 6-6. Vertical Stack

306 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0326-01 -->

Vertical Stack wireframe. Header is followed by one full-width Featured Content block.
Below are six smaller blocks in two columns and three rows, followed by a full-width Footer.

<!-- PDF_PAGE: 327 -->

# PDF p. 327

Most mobile web screens that must work on devices of different sizes should use this pattern, especially if they contain text-based content and forms. (Immersive content such as a full-screen video or games won't generally use this because it doesn't usually scroll like a text-based screen does.)

When  going  from  one  screen  to  another  is  expensive-as  is  the  case  with  web screens, which take time to download-this pattern is applicable. On the other hand, an  app  that  resides  on  the  device  can  go  from  screen  to  screen  almost  instantly because the content doesn't need to be downloaded. For these, it makes more sense to structure the content into single screen so that the user never needs to scroll vertically -they can just tap or swipe. But vertical scrolling of a long screen is preferable to interminable waits for downloads.

## Why

Devices come in different widths. You can't always anticipate what the actual width in pixels will be, unless you detect the screen width at runtime or build apps for particular devices. (You can create optimized designs for single devices or standard devicespecific widths, but not everyone has the resources to do so.)

A fixed-width design that's too big for the physical device can scroll sideways or be zoomed, but these designs are never as usable as those that let the user simply scroll down.

Font sizes can also change, unbeknownst to you. A Vertical Stack with line-wrapped text elements will adjust gracefully when this happens.

## How

Lay out the screen's content in a scrolling vertical column. Put the most important items on top and lesser important items farther down so that most users can see the essential material.

Useful content-from the user's perspective, that is-should show up in the first 100 pixels (or less) of the Vertical Stack . This top part of the screen is precious real estate. Don't waste it with too-tall logos, ads, or endless toolbars all stacked up into a 'layer cake'  that  pushes  all  the  useful  content  off  the  bottom  of  the  screen.  That  annoys users to no end.

Put form labels above their controls, not next to them, to save horizontal space. You will need all the space you can get to show text fields and choice controls with adequate width.

<!-- PDF_PAGE: 328 -->

# PDF p. 328

Put buttons side by side only if you’re really sure their total width will never be wider
than the visible screen. If the buttons contain long text that might be subject to locali‐
zation or font enlargements, forget it.

Thumbnail images can fit beside text fairly easily, and it’s common to do this in lists
of articles, contacts, books, and so on—see the Collections and Cards pattern. Make
sure the design degrades well when the screen width is reduced to 128 pixels (or
whatever the realistic minimum happens to be when you create your design).

Examples

The sites for ESPN, the Washington Post, and REI (Figure 6-7) demonstrate three
styles of using a Vertical Stack. ESPN places only the most immediately relevant con‐
tent on the home screen, preferring to put the rest behind menu items on a strip at
the top of the screen. The Washington Post puts it all out there; the stack shown in the
figure is just a small fragment of the entire screen! REI simply shows a menu of all the
available places and ways to shop, with a teaser, on its home screen.

Figure 6-7. Vertical Stack on the mobile sites for ESPN, the Washington Post, and REI

308 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0328-01 -->

Three mobile sites illustrate a vertical stack. ESPN’s score and league strip sits above a baseball video; The Washington Post stacks headlines, audio player and article imagery; REI places a gear search above 4th of July Sale + Clearance and Shop the deals.

[Original crop no Drive](https://drive.google.com/file/d/16XSTGh2jjGnqbpJtAkOvkRRcRHWgUGTO/view?usp=drivesdk) `Imagens/designing-interfaces/p0328-01.png`

<!-- PDF_PAGE: 329 -->

# PDF p. 329

Salon.com (Figure 6-8) features a vertical stack layout for its mobile web and mobile
applications. This allows for flexibility in the amount of content it is able to show and
makes it easy for a user to scroll the new articles with their thumb, making it possible
to browse the content using only one hand.

Figure 6-8. Salon.com

The Patterns 
| 
309

<!-- PDF_VISUAL: p0329-01 -->

Salon.com mobile web has a notification strip and a large lead story. The Salon app uses broad linked image tiles for Most Recent, News & Politics and Life Stories, with Salon.com, SalonTV, Listen and Saved tabs at bottom.

[Original crop no Drive](https://drive.google.com/file/d/1kePAs5rfk4-vN2AT2L66HWVTW0uwDeQL/view?usp=drivesdk) `Imagens/designing-interfaces/p0329-01.png`

<!-- PDF_PAGE: 330 -->

# PDF p. 330

Filmstrip

What

Allow users to navigate by swiping back and forth to view content one screen at a
time (Figure 6-9).

Figure 6-9. Filmstrip

Use when

You have screens of content that are conceptually parallel, such as the weather in dif‐
ferent cities or the scores in different sports. Users won’t mind swiping through these
screens, going through several before reaching the one they’re looking for, because
they are all potentially interesting.

This pattern can sometimes be a viable alternative to other navigation schemes for
mobile apps, such as toolbars, tabs, or full-screen menus.

Why

Each item to be displayed can occupy the entire screen; no space needs to be used for
tabs or other navigation.

Because the user can’t jump straight to a desired screen—they must swipe through
others to get there—this pattern encourages browsing and serendipity.

Swiping seems to be a very satisfying gesture for some users.

310 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0330-01 -->

Filmstrip diagram has three same-size vertical panels in a horizontal row.
Only the central panel is within the highlighted viewport. Two double-headed arrows connect its edges to its neighbors.

<!-- PDF_PAGE: 331 -->

# PDF p. 331

A disadvantage of this pattern is that it doesn't scale very well; you can't use too many top-level screens, or users might become irritated at being forced to swipe too many times to get to a desired screen. Another disadvantage is lack of transparency. A new user, just seeing your app for the first time, cannot easily see that swiping is how they get from one screen to another.

## How

Essentially, a Filmstrip is like a carousel for a mobile application's main screens. One difference is that a carousel usually shows metadata-information about the item or screen-and context, such as fragments of the previous and next screens. Mobile apps that use Filmstrip as a top-level organizing device don't generally do that.

If you want to give the user a clue that multiple top-level screens exist, and that they can swipe between them, use a dot indicator like the Weather app uses at the bottom of the screen.

## Examples

The BBC News iPhone app (Figure 6-10) structures its main screens as a Filmstrip . The user can swipe or tap back and forth between the Top Stories, My News, Popular, Video, and Live.

Figure 6-10. BBC News

<!-- PDF_VISUAL: p0331-01 -->

BBC News shows three adjacent destinations, My News, Popular and Video, within a longer horizontal tab strip. My News has By Time / By Topic and an image-led article, Popular shows Most Read ranked items, and Video leads with One-minute World News above Top Stories.

[Original crop no Drive](https://drive.google.com/file/d/1diMYCfqTl7uEIdgdw9lGROn2_KhK9HMi/view?usp=drivesdk) `Imagens/designing-interfaces/p0331-01.png`

<!-- PDF_PAGE: 332 -->

# PDF p. 332

The iPhone’s built-in Weather app (Figure 6-11) uses a Filmstrip to show the weather
in the various geographic locations that the user chooses.

Figure 6-11. iPhone Weather app

312 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0332-01 -->

Apple Weather shows two location-detail panels and the city list. San Francisco is Sunny at 69° and Healdsburg is Sunny at 81°. Hourly Now/4 PM/5 PM/6 PM/7 PM values are 69/69/69/67/65° and 81/80/77/75/69° respectively. The list shows San Francisco 69°, Healdsburg 81°, San Miguel 83°, Grass Valley 73°, Los Angeles 83°, and Guanajuato 80°.

[Original crop no Drive](https://drive.google.com/file/d/1dFBXwQsoivLUWbyqByEZREbjy-tu0-dX/view?usp=drivesdk) `Imagens/designing-interfaces/p0332-01.png`

<!-- PDF_PAGE: 333 -->

# PDF p. 333

Touch Tools

What

Show certain tools in response to a touch or key press. Functions appear in small,
dynamic overlays atop the content.

Netflix (Figure 6-12) is a digital product that allows viewers to watch video content.
The intent is that the user will be mostly focused on the video content but might want
to pause, turn captioning on and off, rewind or fast forward the video from time to
time. The user can invoke the functionality by tapping the screen. The options go
away again after about five seconds of nonuse.

Figure 6-12. Touch Tools on the Netflix mobile application

Use when

You are designing an immersive or full-screen experience, such as videos, photos,
games, maps, or books. To manage that experience, the user will sometimes need
controls—navigation tools, media player tools, information about the content, and so
forth. The tools require significant space but are needed only sometimes.

Why

The content is allowed to dominate the experience most of the time. The user isn’t
distracted by controls taking space and attention away from the content. Remember

The Patterns 
| 
313

<!-- PDF_VISUAL: p0333-01 -->

Netflix Touch Tools on S1:E2 Lies overlay a black player. Back 10 seconds, Play and Forward 10 seconds form a centered group; the timeline is below them, showing 44:40 at far right, with Episodes, Audio & Subtitles and Next Episode below and Close in the top corner.

[Original crop no Drive](https://drive.google.com/file/d/1zezLC-TXnZldBX9YNOn4uGOEH30uAG3v/view?usp=drivesdk) `Imagens/designing-interfaces/p0333-01.png`

<!-- PDF_PAGE: 334 -->

# PDF p. 334

that in a mobile context, space and attention are even more precious resources than
usual.

The user controls the experience by choosing when to show the tools.

How

Show the unadorned content using the full screen. When the user touches the device’s
screen or presses a particular key or softkey, show the tools.

Many apps only show Touch Tools when the user touches a certain region of the
screen. This way, the user doesn’t accidentally bring up the tools just by ordinary han‐
dling of the device.

Show the tools in a small, translucent area that appears to float above the content. The
translucency makes the tools look ephemeral (which they are).

Remove the tools after a few seconds of nonuse, or immediately if the user taps the
screen outside the bounds of the tools. It can be annoying to wait for the tools to go
away by themselves.

Examples

The video player on the iPhone shows Touch Tools when the user taps the indicated
area of the screen (see Figure 6-13). They disappear after about five seconds of non‐
use.

Figure 6-13. YouTube for iPhone Touch Tools

314 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0334-01 -->

YouTube Touch Tools overlay the bohemian spring video with a Swipe hint, central play flanked by previous and next, and a red timeline at 0:09 of 0:19. Other actions are at the top and thumbnails at the bottom.

[Original crop no Drive](https://drive.google.com/file/d/1xHyAgZC66ZI4f_1iQq17Wt9yJjFeFEl_/view?usp=drivesdk) `Imagens/designing-interfaces/p0334-01.png`

<!-- PDF_PAGE: 335 -->

# PDF p. 335

The Apple Notes application (Figure 6-14, left) allows the user to focus on reading the
notes, but upon touching the screen, editing tools appear.

Figure 6-14. Apple Notes and Amazon’s Bottom Navigation

The Patterns 
| 
315

<!-- PDF_VISUAL: p0335-01 -->

Apple Notes leaves the note as the focus and places the visible editing row and keyboard below it, with Done above. Amazon’s footer holds a Top of page control, two columns including Your Orders, Your Lists, Browsing History and Customer Service, then English, United States and Switch Accounts.

[Original crop no Drive](https://drive.google.com/file/d/1ckEHywlUrkqtO5TVjnWUEIjJ6FLJ2bp2/view?usp=drivesdk) `Imagens/designing-interfaces/p0335-01.png`

<!-- PDF_PAGE: 336 -->

# PDF p. 336

Bottom Navigation

What

Place the global navigation at the bottom of the screen. Amazon uses a simple “Bot‐
tom Navigation” system on the global footer of its mobile website (Figure 6-14, right).

Use when

A mobile website needs to show some global navigation links, but these links repre‐
sent low-priority paths through the interface for many users.

Your highest priority on the site’s front screen is to show fresh, interesting content.

Why

The top of a mobile home screen is precious real estate. You should generally put only
the two or three most important navigation links there—if any at all—and devote the
rest of the front screen to content that will interest most users.

A user looking for navigational links can easily scroll to the bottom of a screen, even
when those links are far below “the fold.”

How

Create a set of vertically arranged menu items on the bottom of the screen. Make
them easy to tap with a finger on touch screens—stretch them across the full width of
the mobile screen, if necessary, and make the text large and readable.

In a mobile application, you probably aren’t trying to fit an entire site map into the
footer—you have room for only a few well-chosen links. But the idea is similar:
instead of taking up too much top-of-screen space for navigation, you can push it to
the bottom of the screen, where real estate is less valuable.

Examples

NPR puts a footer across the bottom of each of its screens (Figure 6-15, left). It
includes standard navigational links and a text-only version.

REI uses a more web-like simple footer links and a large button with its 800 number
(Figure 6-15, right) that is a good size for mobile use.

316 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_PAGE: 337 -->

# PDF p. 337

Figure 6-15. NPR’s Bottom Navigation and REI’s footer

The Patterns 
| 
317

<!-- PDF_VISUAL: p0337-01 -->

NPR’s footer groups ABOUT NPR and GET INVOLVED links, such as Overview, Corrections, Support Public Radio and NPR Events, over a legal section. REI’s dark footer uses two columns for Your Online Account, Shipping Info, Return Policy, Gift Cards, Store Locator and Help Center, with a green support phone button below.

[Original crop no Drive](https://drive.google.com/file/d/1ib0gpZt2Q3-en3er9rbntKtQFsqrfd3n/view?usp=drivesdk) `Imagens/designing-interfaces/p0337-01.png`

<!-- PDF_PAGE: 338 -->

# PDF p. 338

Collections and Cards

What

Collections are series of thumbnail photos that serve as a list of items from which a
user can choose, as illustrated in Figure 6-16. Cards are similar but they contain con‐
tent and functionality. You will see these used frequently on ecommerce sites, sites
that have video content, and news sites.

Figure 6-16. The Collections and Cards pattern

Use when

You need to show lists of articles, blog entries, videos, applications, or other complex
content. Many or all of these have associated images. You want to invite the user to
click or tap these items and view them.

318 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0338-01 -->

Collections and Cards wireframe has a header band and two labeled-section placeholders.
Each section uses two columns. The upper section has four rectangular cards in two rows. The lower section has six in three rows.

<!-- PDF_PAGE: 339 -->

# PDF p. 339

Why

Thumbnail images improve text-only lists because they look appealing, help identify
items, and establish a generous height for the list items.

Reading conditions on mobile devices are rarely ideal. By adding colorful images, you
can improve the visual differentiation among items, which helps people scan and
parse the list quickly.

Many news and blog websites have converged on this design pattern as a way to show
links to their articles. They look more appealing, and more “finished” than similar
sites that list only article titles or text fragments.

How

Place a thumbnail image next to the text of the item. Most sites and apps put the
thumbnail on the left.

In addition to picture thumbnails, you can include other visual markers, such as five-
star ratings or icons representing people’s social presence.

Don’t be afraid to use bright or saturated colors. You probably wouldn’t design so
much visual stimulation in a desktop context, but in a mobile context, it works. Even
if the colors seem garish, don’t worry—small screens can handle strong colors better
than large screens can.

Examples

Many news sites use this pattern to show their articles, and videos and other media fit
this pattern naturally. These help a user scan down a list and pick out items. Jacobin,
NPR and The Atlantic offer examples of this pattern effectively for their feature arti‐
cles, in Figure 6-17.

This pattern is extremely versatile for most contexts. In the example in Figure 6-18,
you will see a variety of apps that show a variation of the thumbnail and text or card
list.

The Patterns 
| 
319

<!-- PDF_PAGE: 340 -->

# PDF p. 340

Figure 6-17. Jacobin, NPR, and The Atlantic iPad apps

320 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0340-01 -->

Jacobin uses a masthead over large and small story cards, NPR places a vertical program/navigation list beside a dense set of audio tiles with playback controls, and The Atlantic pairs a prominent article card with rails of smaller stories.

[Original crop no Drive](https://drive.google.com/file/d/1o9s0jMGqPo35yrMLAD8lu3JjhK_nS8oL/view?usp=drivesdk) `Imagens/designing-interfaces/p0340-01.png`

<!-- PDF_PAGE: 341 -->

# PDF p. 341

Figure 6-18. Hulu, CNN, Jigsaw and Pinterest iPad apps

The Patterns 
| 
321

<!-- PDF_VISUAL: p0341-01 -->

Hulu shows a large dark hero with a row of posters; CNN uses a regular gallery of image-topped news cards; Jigsaw combines oversized product images in a spare row beside filters; Pinterest uses variable-height image cards in a masonry-like collection.

[Original crop no Drive](https://drive.google.com/file/d/1IR5zRuLcgk5nVqX1XX4twk7_MAHz8pRp/view?usp=drivesdk) `Imagens/designing-interfaces/p0341-01.png`

<!-- PDF_PAGE: 342 -->

# PDF p. 342

Infinite List

What

An Infinite List shows more and more content as the user scrolls to the bottom of a
long list, as demonstrated in Figure 6-19.

Figure 6-19. Infinite scrolling

322 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0342-01 -->

Infinite scrolling wireframe shows a vertical series of content blocks.
A dashed viewport intersects a block and an orange arrow points down. More blocks continue below the visible boundary.

<!-- PDF_PAGE: 343 -->

# PDF p. 343

Use when

You need to show long lists of email messages, search results, an archive of articles or
blog posts, or anything else that is effectively “bottomless.”

Users are likely to find desired items near the top, but they sometimes need to search
further.

Why

The initial loading of a screenful or two of items is fast, and the user isn’t forced to
wait for a very long initial screen load before they see anything useful.

Each subsequent loading of a new chunk of items is also fast, and it’s under user con‐
trol—the user decides when (and whether) they need to load more items.

Because the new items are just appended to the current screen, the user never needs
to context-shift by going to a new screen to see new items, as they would with pagina‐
ted search results.

How

When the screen or list is initially sent to the mobile device, truncate the list at a rea‐
sonable length. That length will vary greatly with item size, download time, and the
user’s goal—is the user reading everything, or just scanning a large number of items
to find the one they want (as with search results)?

At the bottom of the scrolled screen, put a button that lets the user load and show
more items. Let the user know how many more will be loaded.

Alternatively, you could use no button at all. After the user has loaded and can view
the first chunk of items, silently start loading the next chunk. Append them to the
visible list when they’re ready, and the user has scrolled down to the end of the origi‐
nal list. (This is your clue that the user might want to see more. If the user doesn’t
scroll down, don’t bother getting more items.)

In software engineering, this well-known approach to managing lists of undefined
length is often called lazy loading.

Examples

Several iPhone applications use Infinite List, including Mail, as well as third-party
apps such as Facebook (Figure 6-20, left). The Facebook mobile web, like the full-size
Facebook screen, loads up the first several screens of updates and then lets the user
load more.

The Patterns 
| 
323

<!-- PDF_PAGE: 344 -->

# PDF p. 344

Apple’s email application (Figure 6-20, right) offers an endless scroll to accommodate
varying lengths of email a user might have in their inbox.

Figure 6-20. Facebook and Apple iOS email

324 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0344-01 -->

Facebook’s mobile story row and Your Memories on Facebook article card sit under the What’s on your mind? prompt. iOS Mail’s Inbox shows Search and successive messages such as Vrbo, DocuSign and City Box Office, with no pagination row visible.

[Original crop no Drive](https://drive.google.com/file/d/11b0P0zI521BStbTvIwbQMJoBM5R62WeK/view?usp=drivesdk) `Imagens/designing-interfaces/p0344-01.png`

<!-- PDF_PAGE: 345 -->

# PDF p. 345

What

Leave lots of space around tappable UI elements. On devices with touch screens, put large margins and whitespace around buttons, links, and any other tappable control.

Figure 6-21. Generous Borders



Use when

You need to use  buttons  with  text  labels,  or  a  list  of  items,  or  ordinary  text-based links-in short, any touch target that isn't already large on the screen.

Why

Touch targets must be large enough for fingers to tap successfully. In particular, they need to be tall enough, which is challenging for buttons and links that consist only of text.

How

Surround  each  touch  target  with  enough  inner  margin,  border,  and  surrounding whitespace to make a sufficiently large hit target for fingertips.

One trick is to make the whitespace immediately surrounding a target tappable. The button will look the same size, thus fitting into your visual design as expected, but you gain a few pixels of sensitivity in each direction around the button. Exactly how big to make these targets is a very good question. Ideally, you want a size that ends up large  enough  on  the  physical  device  to  be  manipulated  by  most  people-many  of whom will have large fingers. Some others will not have great control over their fingertips. Yet others will be using their mobile devices in challenging conditions: bad light, moving vehicles, little attention to spare.

<!-- PDF_VISUAL: p0345-01 -->

Generous Borders diagram. The small visible rectangle is labeled Button or image.
A dashed orange boundary is wider and taller than that rectangle and is labeled “Tappable” area.

<!-- PDF_PAGE: 346 -->

# PDF p. 346

So ultimately, how big should you make your targets? It depends on what device and
resolution you are designing for, but here are a couple of dimensions for reference:

• 48 × 48 dp (9 mm) for Android devices

• 44 pt × 44 pt for Apple iOS

Examples

Autodesk’s Sketchbook application (Figure 6-22, left) for the iPhone reliably puts
plenty of margin space around its touch targets. The entire application has a relaxed,
uncramped feeling.

The Zoom mobile app (Figure 6-22, right) has large buttons that make it easy for a
finger to hit the touch target.

Figure 6-22. Autodesk’s Sketchbook and Zoom app

326 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0346-01 -->

Sketchbook opens a panel with Log In, New Sketch, Gallery, Share, Preferences and Support in spaced icon cells. Zoom’s Meet & Chat shows four distinct large controls, New Meeting, Join, Schedule and Share Screen, above the chat list and lower navigation.

[Original crop no Drive](https://drive.google.com/file/d/10VO3mshW9zG9cIeaMHYCFQAu231IIkTo/view?usp=drivesdk) `Imagens/designing-interfaces/p0346-01.png`

<!-- PDF_PAGE: 347 -->

# PDF p. 347

The Instacart app (Figure 6-23) is similar, though its visual styling is quite different.
The buttons for key actions—“add item,” navigation elements—are distinctive.

Figure 6-23. Instacart

The Patterns 
| 
327

<!-- PDF_VISUAL: p0347-01 -->

Instacart Rainbow Grocery screen shows search and delivery controls, then Your Items with View more and separate plus controls beside products. Home, Search, Browse, Coupons and Your Items form the bottom navigation.

[Original crop no Drive](https://drive.google.com/file/d/1QgyGQ9VIgIPvMEG5sEzZohzVq5L2SBRq/view?usp=drivesdk) `Imagens/designing-interfaces/p0347-01.png`

<!-- PDF_PAGE: 348 -->

# PDF p. 348

Loading or Progress Indicators

What

Use microinteraction (a single task-based event with a device) animations used to
inform the user that something is going to happen but it just hasn’t appeared on the
screen yet. You can use these to indicate an unspecified or estimated amount of time
it will take for the screen to load or for a task to be completed and show on the
screen. Done well, they can make a slow download bearable and even be a way to cre‐
ate a brand-building moment.

Use when

The user has to wait for content to load, especially in a screen that changes dynami‐
cally in response to user interaction.

Why

Loading new content can be slow and erratic over mobile connections. You should
always show as much of a partially loaded screen as you can so that the user can
actually see something useful.

In general, progress indicators make loading times appear faster to a user. They are
reassured that something is actually happening in response to a gesture, especially
when that indicator appears where the gesture occurred.

How

Show as much of the screen as can be loaded quickly, but if part of it takes a long
time, such as a graphic or video, show a lightweight animated progress indicator
where the graphic will appear. (The mobile platform might supply a default
indicator.)

When the user initiates an action that causes part of the screen to be reloaded—or
loads a whole new screen—show a progress indicator in situ on the screen.

328 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_PAGE: 349 -->

# PDF p. 349

Examples

Trulia (Figure 6-24, left) is a real estate application that uses an infinite loop on the
top of the screen to indicate the screen is loading, and image placeholders to let the
user know something is about to happen.

SoundHound (Figure 6-24, right) is an app that allows a user to “listen” to music to
search for the name and artist of a song. After a user taps the button to listen to a
song, a beautiful and simple animation starts to indicate that the system is listening
and searching for a match.

Figure 6-24. The Trulia loading screen and SoundHound’s animated progress indicator

The Patterns 
| 
329

<!-- PDF_VISUAL: p0349-01 -->

Trulia pairs a spinner above the brand name with skeleton lines and large gray image placeholders. SoundHound shows Listening over colorful circular animation around its central logo, with an X near the lower corner.

[Original crop no Drive](https://drive.google.com/file/d/1FKmEOerE4s2E05eZu-LE6xyQnLOzVpDp/view?usp=drivesdk) `Imagens/designing-interfaces/p0349-01.png`

<!-- PDF_PAGE: 350 -->

# PDF p. 350

When an iPhone installs a new app, a miniature circular progress indicator appears
over the app’s icon to show how far it’s gotten with the download (see Figure 6-25).
It’s cute, and its meaning is unmistakable.

Figure 6-25. iPhone’s app installation progress indicator

330 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0350-01 -->

iPhone home-screen installation appears in two states, Waiting… and Loading…, under the same app icon. A circular overlay on the icon changes as loading starts, while unchanged icons like SoundCloud, Tablet Hotels, Vrbo and Chipotle establish the surrounding grid.

[Original crop no Drive](https://drive.google.com/file/d/1JqwX7exw8JNZY_-42KOtGctaiHZaoWtE/view?usp=drivesdk) `Imagens/designing-interfaces/p0350-01.png`

<!-- PDF_PAGE: 351 -->

# PDF p. 351

## What

Use the features that come for 'free' with your mobile device. Some examples of these are direct links to other apps, such as the camera, the phone dialer, map, or browser; and prefilling  credit  card  passwords  and  address  with  data  from  the  user's  current context.

## Use when

The  mobile  app  shows  data  that  is  'connectable'  in  obvious  ways,  such  as  phone numbers and hyperlinks.

More  subtly,  your  app  can  offer  ways  to  capture  images  (via  the  device  camera), sound, or video.  It  might  even  be  aware  of  social  networking  conventions,  such  as Facebook  or  Twitter  usernames.  In  all  cases,  your  app  might  direct  the  user  to another app to perform these device-based functions.

## Why

A user can see only one mobile app at a time, even when multiple apps are being used at once, and it's annoying to switch between them by hand.

Mobile devices often have enough context and available functionality to offer intelligent paths between apps.

As  of  this  writing,  mobile  devices  have  no  good  way  to  arbitrarily  shuffle  small amounts of information from one application to another. On the desktop, you can easily  type,  or  use  copy  and  paste,  or  even  use  the  filesystem.  Y ou  don't  have  those options on a mobile platform. So, you need to support moving  that data automatically.

## How

In your app, keep track of data that might be closely associated with other apps or services. When the user taps or selects that data, or uses special affordances that you provide, open another app and handle the data there.

Here  are  some  examples.  Consider  all  the  ways  that  data  in  your  app  can  connect directly to other mobile functions:

- Phone numbers connect to the dialer
- Addresses connect to the map, or to the contacts app
- Dates connect to the calendar

<!-- PDF_PAGE: 352 -->

# PDF p. 352

• Email addresses connect to the email app

• Hyperlinks connect to the browser

• Music and videos connect to media players

In addition, you might be able to do such things as take a picture, or use a map,
entirely within the context of your application.

You can do some of this on a desktop, but the walled-garden nature of many mobile
devices makes it easier to launch the “right” app for certain kinds of data. You don’t
need to decide which email reader to use, or which address or contact management
system, and so on. Plus, many mobile devices supply a phone dialer, a camera, and
geographic location services.

Examples

Citizen (Figure 6-26) is a live information reporting application that uses geolocation
data to keep the user informed about crime and other activity that is going on around
them. When a user wants to contribute information, the app uses the user’s geoloca‐
tion data and invokes the phone’s camera or video recording functionality so that the
user can post it directly from the app.

Figure 6-26. Citizen

332 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0352-01 -->

Citizen combines a dark Bay Area map with red incident points and a Recent card. The card shows Phone Snatched in Robbery at Cesar Chavez & Guerrero St, a recency marker, and view, comment and reaction icons.

[Original crop no Drive](https://drive.google.com/file/d/1ZCgx3G0U3X4v3UilrU7fDP_tkZFMQXvA/view?usp=drivesdk) `Imagens/designing-interfaces/p0352-01.png`

<!-- PDF_PAGE: 353 -->

# PDF p. 353

Simple (Figure 6-27) is a banking application. To deposit a check, the camera func‐
tionality is invoked and the checks information is read by the application.

Figure 6-27. Simple’s integration with the camera

The Patterns 
| 
333

<!-- PDF_VISUAL: p0353-01 -->

Simple’s Check Front screen places a document within a rectangular capture guide beside a round camera control. It repeats the instruction to place the check flat on a well-lit, non-reflective surface.

[Original crop no Drive](https://drive.google.com/file/d/1isQw_ON7_qDVapCconUFweaWzOiFUuhF/view?usp=drivesdk) `Imagens/designing-interfaces/p0353-01.png`

<!-- PDF_PAGE: 354 -->

# PDF p. 354

Google’s Calendar application (Figure 6-28) integrates with the phone, maps, contact
lists, and email.

Figure 6-28. Google’s Calendar app

Make It Mobile

It isn’t difficult to see that smartphone and tablet interfaces are not afterthoughts but
critical to the success of digital products. The mobile web or application you create
might be the primary way a user experiences your brand, so give special attention to
the small details, microinteractions, usability, and the mobile context of use.

334 
| 
Chapter 6: Mobile Interfaces

<!-- PDF_VISUAL: p0354-01 -->

Google Calendar shows an agenda and the same agenda beneath an expanded June month grid. SF Design Week and other schedule cards align below day labels. A blue circle marks a date and a multicolored plus button stays at lower right.

[Original crop no Drive](https://drive.google.com/file/d/1NTW6Fb2hvkijOOLdQqA6RJuG8L1yHAKJ/view?usp=drivesdk) `Imagens/designing-interfaces/p0354-01.png`
