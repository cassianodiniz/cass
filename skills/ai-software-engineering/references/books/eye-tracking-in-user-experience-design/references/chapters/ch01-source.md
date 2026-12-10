# Introduction to Eye Tracking

<!-- PDF_PAGE: 22 -->

# PDF p. 22

1

Introduction to Eye Tracking

Andrew Schall1 and Jennifer Romano Bergstrom2,    1Spark Experience, Bethesda, MD, USA,    2Fors Marsh

Group, Arlington, VA, USA

Abstract

This chapter contains a brief history of eye tracking and how it has become a valuable
methodology for user experience researchers. Readers will gain a basic understanding of how
eye trackers can track the location of a user’s eye gaze and common visualizations used to
analyze the eye-tracking data output.

Keywords

eye tracker; eye tracking; history of eye tracking; user experience; user
research; UX; vision science

What is eye tracking?

Eye tracking is a methodology that helps researchers understand visual
attention. With eye tracking, we can detect where users look at a point in
time, how long they look at something, and the path their eyes follow
(Figure 1.1). Eye tracking has been applied to numerous fields including
human factors, cognitive psychology, marketing, and the broad field of
human–computer interaction. In user experience research, eye tracking
helps researchers understand the complete user experience, even that which
users cannot describe.

<!-- PDF_PAGE: 23 -->

# PDF p. 23

FIGURE 1.1 Participant using a computer equipped with an eye tracker. (Courtesy of Tobii Technology.)



## How eye tracking works

An  eye  tracker  is  a  tool  that  allows  user  experience  (UX)  researchers  to observe  the  position  of  the  eye  to  understand  where  an  individual  is looking.  Most  modern  eye  trackers  rely  on  a  method  called  corneal reflection to detect and track the location of the eye as it moves. Corneal reflection  uses  a  light  source  to  illuminate  the  eye,  which  then  causes  a reflection that is detected by a high-resolution camera. The image captured by the camera is then used to identify the reflection of the light source on the  cornea  and  in  the  pupil,  as  shown  in  Figure  1.2.  Advanced  image processing algorithms are then used to establish the point of gaze related to the eye and the stimuli.

<!-- PDF_VISUAL: p0023-01 -->

A seated participant uses a keyboard and mouse in front of a desktop monitor. A separate tripod is visible beyond the far edge of the work surface. A wall mirror shows the participant and monitor from another angle.

[Original crop no Drive](https://drive.google.com/file/d/1OPfDt6yatbzEDfIzn0bdlgyQ0TB4tXnB/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0023-01.png`

<!-- PDF_PAGE: 24 -->

# PDF p. 24

FIGURE 1.2 A conceptual illustration of how eye-tracking technology works.

The same eye-tracking methodology applies no matter what the individual is looking at. Even though our vision appears extremely stable, the eye is constantly moving around to help construct a complete picture of what we are looking at. This process is divided into fixation and saccades. A fixation is the pause of the eye movement on a specific area of the visual field. These pauses are often extremely brief, as the eye continually performs saccades. Saccades are rapid movements of the eye from one fixation to another to help the eye piece together a complete scene of what an individual looks at. You might assume  that  fixations  and  saccades  give  us  a  clear  picture  of  what  an individual perceives, but this is not the whole story. Fixations take place in our foveal vision, which accounts for nearly half of the visual information sent to our brain (see Figure 1.3). This part of our vision is highly detailed and provides complete clarity about what we are looking at. Our primary attention is usually focused on what we register in our foveal vision. Eye  trackers only  track what  is registered in  an individual's  foveal  vision.  Unfortunately,  this  only  accounts  for  less  than 8% of our visual field (Tobii Technology, 2010).

<!-- PDF_VISUAL: p0024-01 -->

A camera emits Near-infrared light toward an eye shown in cross-section. Its target labels are Cornea, Iris and Pupil, in that order from top to bottom. Below, two views of an eye show intersecting measurement lines around the pupil; the second has a red target overlay.

<!-- PDF_PAGE: 25 -->

# PDF p. 25

FIGURE 1.3 Representation of the human visual field. (Courtesy of Tobii Inc.)



The rest of our vision is composed of parafoveal and peripheral vision. These  regions  surround  our  foveal  vision  and  help  us  to  gain  a  sense  of what is happening around us. These types of vision are almost certainly the result  of  evolution  where  our  ancestors  needed  to  worry  about  potential predators  out  of  the  corner  of  their  eye.  Stimuli  registered  in  either parafoveal  or  peripheral  vision  tend  to  be  things  that  involve  a  lot  of movement (again, think about human evolution). The stimuli detected are low resolution and only give us a sense of an object's general color, shape, and motion (Rayner, 1998). While  we  cannot  detect  the  details  of  objects  in  these  regions  of  our vision, our brain is pretty good about theorizing what the object could be. This is an extremely powerful capability that provides us with the ability to scan a website and get the lay of the land within a few moments without carefully  reading  all  of  the  content.  Our  mind  can  compose  a  high-level

understanding of a scene within seconds.

<!-- PDF_VISUAL: p0025-01 -->

The dashed regions are nested around the directed gaze. The legend reads F: Foveal area (1–2°); Pf: Para-foveal area (2–5°); P: Peripheral area (6–220°). These are the displayed labels and ranges of this representation.

<!-- PDF_PAGE: 26 -->

# PDF p. 26

This makes it tricky to analyze eye-tracking data. Just because a user did not specifically fixate an image does not mean that they are not aware that it is there. They might even be able to identify page elements without fixating them for any detectable period of time. Eye tracking's unique ability to detect and follow the eye as it looks at stimuli has given UX researchers and designers a much better understanding of how the human visual system works.

## What eye trackers can and cannot tell us

An  eye  tracker  can  be  a  powerful  tool  that  gives  us  a  highly  accurate representation and understanding of an individual's eye movement behavior. The three attributes of location , duration , and movement form the basis for this understanding.

## Location

The  location  of  a  user's  eye  gaze  at  a  particular  moment  in  time  (i.e.,  a fixation) provides the most basic unit of analysis for understanding visual attention. Fixations are extremely short and typically only last between 100 and  600  milliseconds.  Fixations  can  be  mapped  to  specific x and y coordinates on a grid that help pinpoint where the user looked on a given display (Figure 1.4).

<!-- PDF_PAGE: 27 -->

# PDF p. 27

FIGURE 1.4  Fixations are mapped to x and y coordinates on a grid.

The challenges with interpreting mapped fixations lie in the fact that just
because a fixation was registered does not necessarily mean that the user
really saw it or that it registered cognitively in their brain. This is often the
case with orphan fixations where the eye may have momentarily rested in a
random area of the screen but did not intentionally look at it, such as when
users complete forms that require created answers, as discussed in Chapter
5. In these cases, users look at the screen, but their attention is elsewhere,
and thus the eye-tracking data are not useful.

The clustering of a number of fixations in a particular region can provide
more evidence that the user deliberately looked at something, and
significantly increases the likelihood that the brain processed it. However,
eye trackers are not mind-reading devices, and they can only tell us what
the person looked at but not why.

Duration

The length of time that a user fixates a particular area on the screen (as
shown in a gaze plot diagram in Figure 1.5) helps us to understand whether
he/she is paying particular attention to a specific visual element. The

<!-- PDF_VISUAL: p0027-01 -->

The Energy Efficiency and Renewable Energy Department of Energy page is overlaid with a rectangular coordinate grid. X runs horizontally and Y vertically. Red circular points and their connecting path appear in the header, navigation, and article image, rather than forming one page-level score.

[Original crop no Drive](https://drive.google.com/file/d/1CTlkxJON_AxNhL3RON2dx8XFlSJr1OiO/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0027-01.png`

<!-- PDF_PAGE: 28 -->

# PDF p. 28

duration of fixations is often extremely short and is typically represented in
milliseconds.

FIGURE 1.5  Eye trackers can detect the length of a given fixation, and
can represent longer and shorter durations by increasing and decreasing the
relative size of the dots in a gaze plot visualization.

Unfortunately, duration is a particularly difficult measurement to
interpret. There are many possible reasons why a user fixates for a
relatively short or long period of time on a particular area. Are they
confused by this element? Do they find it engaging? In order to understand
these measurements we need to look at the data in context with other
research methods. This will be discussed extensively in Chapter 3.

Movement

The movement of a user’s eyes is based on saccades from one fixation to
another and establishes the eye-gaze pattern that reflects how the user
interprets a particular visual stimulus. This pattern provides the basis for

<!-- PDF_VISUAL: p0028-01 -->

The VOA Noticias page has purple, numbered circles of different sizes connected by straight segments. The marks occur over the news image, the story area, and the left navigation. The larger circles around the lead story are visually distinct from the many smaller navigation marks.

[Original crop no Drive](https://drive.google.com/file/d/16tesAKnLDVLNQubs5FfFTckumcw8ZOw2/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0028-01.png`

<!-- PDF_PAGE: 29 -->

# PDF p. 29

understanding the visual hierarchy of a scene. Visual hierarchy refers to the
sequence in which a user views visual elements in a particular scene. For
example, on a website, a user might first notice a large graphic in the center
of the page, then look at the primary navigation, then look at the search box,
and so on. Eye tracking is particularly good at revealing the effectiveness of
how gestalt principles of design influence the order of elements the user
looks at.

Eye tracking past and present

Our ability to understand the human mind has remained relatively primitive
since the earliest days of measuring cognitive and physiological functions.
Only in the last half-century have we made significant technological
advancements that have allowed us to capture and visualize cognitive
processes and to accurately observe visual perception.

A combination of various physiological instruments (discussed further in
Chapter 4), including eye trackers, has helped us understand how the brain
functions in response to various stimuli. Researchers have now gained a
sophisticated understanding of how the human visual system works and
how our minds process visual feedback.

Medieval Torture Devices and Early Eye Trackers

Early attempts at tracking the movements of the eye started in the late
1800  s and were not at all pleasant for study participants. Some of the
earliest devices relied on putting a plaster of Paris covering over the eye
with sticks attached pointing outward. The sticks indicated the position of
the eye relative to what the participant was looking at. Later eye trackers
still used eye coverings but utilized devices similar to today’s contact
lenses. (Duchowski, 2007)

Early eye-tracking studies were reserved for understanding the most
basic hypotheses of how the brain and visual system worked together
(Figure 1.6). The studies were often highly academic and too complicated
and expensive to be applied for commercial uses.

<!-- PDF_PAGE: 30 -->

# PDF p. 30

FIGURE 1.6 Eye tracking visualizations demonstrating that the task given to a person has a strong influence on his or her eye movements. (From Lucskho at en.wikipedia [Public domain], via Wikimedia Commons.)



By the 1940s, systems had been developed that used film recordings of the  eye  to  track  movement.  In  1947,  Paul  Fitts  and  his  colleagues  began using cameras to study the movements of pilots' eyes as they used cockpit controls and instruments to land an airplane (Figure 1.7). This was one of the  earliest  eye-tracking  usability  studies;  its  goal  was  to  systematically study  users  interacting  with  an  interface  to  improve  the  system's  design (Jacob &amp; Karn, 2003).

<!-- PDF_VISUAL: p0030-01 -->

Seven traces from 3 min. recordings of the same subject use the same room image but different task instructions:

1. Free examination.
2. Estimate material circumstances of the family.
3. Give the ages of the people.
4. Surmise what the family had been doing before the arrival of the unexpected visitor.
5. Remember the clothes worn by the people.
6. Remember positions of people and objects in the room.
7. Estimate how long the visitor had been away from the family.

[Original crop no Drive](https://drive.google.com/file/d/1CM8jfjxGLqxtHugQMDZt8fUotm3Jp0OO/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0030-01.png`

<!-- PDF_PAGE: 31 -->

# PDF p. 31

FIGURE 1.7 Cockpit designs were one of the earliest interfaces studied in human factors research and also some of the earliest practical applications of eye tracking. (From Forward (Fg Off), Royal Air Force official photographer [Public domain], via Wikimedia Commons.)



The evolution of the video-based eye tracker in the 1960s and 1970s gave birth  to  a  new  generation  of  eye  trackers  and  opened  up  possibilities  for additional  uses  for  eye  tracking  (Figure  1.8).  Unfortunately,  while  the technology became more accessible to researchers, participants still suffered  from  a  highly  intrusive  device  that  required  a  head  restraint  and bite bar. These still primitive eye trackers, shown in Figure 1.9, obviously made it impossible to simulate a comfortable and realistic environment for users of a system.

<!-- PDF_VISUAL: p0031-01 -->

The black-and-white cockpit photograph shows the instrument panel and both pilot positions from behind the seats. Displays, gauges and controls are distributed across the aircraft interior.

[Original crop no Drive](https://drive.google.com/file/d/1o72UOhWJRZo7QGncB9Q59e3rMT-pE11H/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0031-01.png`

<!-- PDF_PAGE: 32 -->

# PDF p. 32

FIGURE 1.8 An early remote eye tracker. (Courtesy of ASL Inc.)

<!-- PDF_VISUAL: p0032-01 -->

The participant sits in front of a separate display, with the labeled Eye View Monitor System equipment stack to the left. The apparatus is not mounted on the head.

[Original crop no Drive](https://drive.google.com/file/d/1GLqNiY4gVMvIAH1asickNu-iuC-qXr2H/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0032-01.png`

<!-- PDF_PAGE: 33 -->

# PDF p. 33

FIGURE 1.9  Early eye trackers required participants to be extremely still
during operation and often used uncomfortable bite bars or chin rests to
keep the head stationary. (From Yarbus, A. L. [GFDL

(http://www.gnu.org/copyleft/fdl.html) or CC-BY-SA-3.0

(http://creativecommons.org/licenses/by-sa/3.0)], via Wikimedia Commons.)

The late 1990s brought about the modern day eye tracker that many
researchers in the UX industry use today. New breakthroughs in both
hardware and software design allowed the eye tracker to leave the academic
arena and be incorporated into commercial user experience labs.

Maturity of Eye Tracking into a User Experience
Research Tool

<!-- PDF_VISUAL: p0033-01 -->

Two views of the same free-standing equipment frame show adjustable supports and optical components. The text in the photograph reads “The apparatus used in recording eye movements.”

[Original crop no Drive](https://drive.google.com/file/d/1ioLqxYH5FIe5yd1doRsnfo5RkEpimdYy/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0033-01.png`

<!-- PDF_PAGE: 34 -->

# PDF p. 34

We are at the beginning of a golden age for eye tracking in user experience research. Many major academic and commercial labs have an eye tracker or plan to purchase one in the near future. The technology has been available for  over  50  years,  so  why  is  eye  tracking  now  becoming  such  a  popular tool? In the past, eye tracking had only been accessible to those with a highly advanced understanding of human physiology, engineering, and computer science. Users of these systems had to have extensive training in order to properly operate the equipment. Making sense of the data (Figure 1.10) was extremely cumbersome  and  time-consuming, requiring researchers to conduct  analyses  by  hand.  The  outcome  from  eye-tracking  research  was often too complex for laymen to understand and did not easily contribute to design recommendations.



FIGURE 1.10 Sample of raw data output from eye tracker.

Fast-forward to the twenty-first century and we find ourselves with both hardware and software that are both researcher and participant friendly. No longer are we slaves to the technology; instead researchers can seamlessly integrate eye tracking into their user-centered design practices with minimal accommodation.

<!-- PDF_VISUAL: p0034-01 -->

Headers visible in the eye-tracker raw export: Timestamp, Number, GazePointXLeft, GazePointYLeft, CamXLeft, CamYLeft, DistanceLeft, PupilLeft, ValidityLeft, GazePointXRight, GazePointYRight, CamXRight, CamYRight, DistanceRight, and PupilRight. This is a sample-level export with separate left- and right-eye fields. The selection box highlights sample Number 30.

Selected cells checked in the original raster (one example record):

| Timestamp | Number | GazePointXLeft | CamYLeft | GazePointXRight |
|---:|---:|---:|---:|---:|
| 117 | 0 | 400.617 | 0.6374704 | 400.9024 |

The preceding partial record shows Timestamp 95 without a sample number in the visible area. The original shows sample numbers 0 to 41, with the last row touching the image edge. These are displayed sample values, not computed results or an exhaustive data export.

[Original crop no Drive](https://drive.google.com/file/d/1VCPOGMDN9lKEfbnzeDuLPIsWTeOXfp-6/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0034-01.png`

<!-- PDF_PAGE: 35 -->

# PDF p. 35

Hardware Designed for Quick and Easy Data
Capture

Advancements in remote eye-tracker technology now make it possible to
calibrate the participant’s eyes in a matter of seconds. Eye trackers today
are extremely accurate, can track diverse populations (see Chapters 12 and
13), and retain their calibrations for long periods of time (Figure 1.11). The
operation of eye trackers today requires minimal training and does not
require a dedicated technician during use.

FIGURE 1.11  Example eye tracker calibration sequence.

Participant Friendly

Gone are the days of clamping down participants’ heads into a vice and
sticking a bite bar into their mouths. Today’s eye-tracking technology has
been miniaturized and integrated into computer monitors or as standalone
devices that are no longer physically connected to the participant (Figure
1.12). The technology is so covert that participants often have no indication
that they are being tracked except for the brief calibration that takes place at
the beginning of the study session. As researchers, we want the eye tracker

<!-- PDF_VISUAL: p0035-01 -->

Sequence in the five-point calibration illustration: 1 bottom left → bottom right; 2 bottom right → center; 3 center → top right; 4 top right → top left; 5 top left → bottom left. The returning lower-left target is bright red, while the other four points are pale pink.

<!-- PDF_PAGE: 36 -->

# PDF p. 36

to be completely unobtrusive; we want participants to forget that it is even
there.

FIGURE 1.12  Participant using a computer with eye tracker. (Courtesy of

Tobii Technology.)

Analysis Software Designed for User Experience
Researchers

The eye trackers that UX professionals use today come with software suites
(as shown in Figure 1.13) that instantaneously produce visualizations of the
eye-tracking data and automate a significant amount of tasks that previously
took weeks to analyze manually.

<!-- PDF_VISUAL: p0036-01 -->

The participant sits at a laptop with an eye-tracking screen setup, using the mouse with the right hand. Another person sits across the desk at a separate laptop.

[Original crop no Drive](https://drive.google.com/file/d/1n3Uj7yHAiWF2fvrsUA-paZ6rhjXt581V/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0036-01.png`

<!-- PDF_PAGE: 37 -->

# PDF p. 37

FIGURE 1.13 SMI's BeGaze eye tracking analysis software. (Courtesy of SensoMotoric Instruments Inc.)



The output from these software packages help to highlight where the user looked, the length of time they looked there, and the gaze pattern their eyes followed. Some of the most commonly used visualizations include the heat map and gaze plot (Figure 1.14).

<!-- PDF_VISUAL: p0037-01 -->

The BeGaze application puts a heat map over a video preview, with the brightest regions on the standing figures. A list of data/settings panels sits on the left. Filmstrip thumbnails and playback/selection controls are below the preview, with a selected interval shown in blue.

[Original crop no Drive](https://drive.google.com/file/d/1yrzEpWm25P6oXGzSQmY_VndGG4r1OE7z/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0037-01.png`

<!-- PDF_PAGE: 38 -->

# PDF p. 38

FIGURE 1.14 A heat map based on fixation count.



A heatmap is a visualization that uses different colors to show the amount of fixations participants made or for how long they fixated areas. Heat maps are color coded: red is typically used to indicate a relatively high number of fixations or duration and green the least, with varying levels in between. An area with no color on a heat map signifies that the participants may not have fixated  on  the  area.  This  does  not  necessarily  mean  they  did  not see anything-they may have looked there for a short period or may have only registered  peripherally,  but  it  may  have  not  been  detectable  by  the  eye tracker (Figure 1.15).

<!-- PDF_VISUAL: p0038-01 -->

Fixation-count heat map for the U.S. Department of Energy Solar Energy Technologies Program page. The strongest colors include the left navigation and a patch in the upper article text below “PV in Use: Getting the Job Done with Solar Electricity.”

[Original crop no Drive](https://drive.google.com/file/d/1TMJavm0vus6HqBQvdoHYZT0ZwlmSCJek/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0038-01.png`

<!-- PDF_PAGE: 39 -->

# PDF p. 39

FIGURE 1.15 A heat map based on fixation duration for the same group of participants as shown in Figure 1.14.



Gaze  plots  are  a  visual  representation  of  fixations  and  saccades  for  a particular time frame. In most software applications, fixations are represented  by  dots,  and  saccades  are  lines  connecting  the  dots  (Figure 1.16). Fixations are typically numbered to show the order of the fixations and can vary in size to illustrate the duration of the fixation.

<!-- PDF_VISUAL: p0039-01 -->

Fixation-duration heat map on the same Solar Energy Technologies Program page, with the clearest hotspot concentrated in the left navigation. Article text that had colored patches in the fixation-count view is visibly less prominent here.

[Original crop no Drive](https://drive.google.com/file/d/11Ijqr16A7F1NccPRCFZxZOW31mgCNCFI/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0039-01.png`

<!-- PDF_PAGE: 40 -->

# PDF p. 40

FIGURE 1.16 Example of a gaze plot diagram representing fixations from one individual participant.



Areas of interest (AOIs) help researchers analyze the various components of  a  visual  scene  (Figure  1.17).  Researchers  can  categorize  regions  of  a display  into  geometric  shapes  that  correspond  to  elements  on  the  screen. For  example,  in  analyzing  the  various  components  of  a  website,  the researcher  may  want  to  create  AOIs  for  the  primary  and  secondary navigation, search box, graphical, and textual elements.

<!-- PDF_VISUAL: p0040-01 -->

The HealthCare.gov gaze plot overlays red numbered fixation circles and the line segments between them. Fixation 1 is on the person’s head. Fixation 16 is near the upper navigation. Lower numbered marks also appear near the left and bottom portions of the page.

[Original crop no Drive](https://drive.google.com/file/d/1CSlMMTvdEpo3liuYMeQDI5gG4CsP4DRl/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0040-01.png`

<!-- PDF_PAGE: 41 -->

# PDF p. 41

FIGURE 1.17 Example of AOIs defined for an analysis of different components of a web page.

<!-- PDF_VISUAL: p0041-01 -->

The color-coded areas of interest on VOA Noticias are:

| AOI label | Color and position |
|---|---|
| Top Nav | Teal band across the top |
| Left Nav | Yellow vertical strip down the left |
| Headline Photo | Green rectangle in the upper content area |
| Top News | Purple middle column |
| Right Feature | Blue right column |
| News Carousel | Brown horizontal band below the main story |
| News by Topic | Orange area lower in the main column |

[Original crop no Drive](https://drive.google.com/file/d/1cfRc-28LlwvZEYA2mwKkItUweBPIRlQ_/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0041-01.png`

<!-- PDF_PAGE: 42 -->

# PDF p. 42

The data from AOIs can be aggregated across participants to understand
the order in which particular areas were viewed, how often the areas were
viewed, and how long they were viewed.

These analysis tools make it relatively easy to analyze the results from an
eye-tracking study. A trained researcher can adjust the settings for these
visualizations to understand what the user saw at a specific time in context
of what they were doing (i.e., a particular task).

Eye tracking can empower your design team

We all know that a picture is worth a thousand words. Just as the power of
eye tracking lies in its ability to capture visual feedback, the output it
generates can be equally as powerful to empower your design team.

I use eye tracking pictures in my workshops on
writing for the web. They make the case
immediately and visually for some of my key points.
The typical F pattern for content rich pages
convinces workshop participants to put the key
message first. An eye-tracking picture from the test
of a landing page convinces workshop participants
that people don’t focus on large pictures or
congratulatory marketing messages when they are
moving quickly towards the information they need.

Janice (Ginny) Redish, President of Redish & Associates, Inc. and author of
Letting Go of the Words–Writing Web Content that Works, 2nd edition, 2012

As user-centered design advocates, we are always seeking ways to
encourage the design team to observe user research sessions. The eye
tracker’s ability to produce real-time eye-gaze output has helped to
captivate team members and has been a key motivator in getting them to

<!-- PDF_PAGE: 43 -->

# PDF p. 43

attend sessions. Beyond simply the “cool factor,” the team can immediately
“see” if users are looking where they expected users to look.

UX designers are often shocked when interface elements that they have
spent months on receive barely a glance by users. Observing eye tracking in
real time can be a humbling experience for designers and yet often results in
them being an advocate for using the technology for future research studies.

Eye tracking makes it clear very quickly, exactly
what users are and aren’t looking at. None of our
other research methods such as gathering analytics,
A/B testing designs or even non-eye tracking
usability tests give us such clear and decisive data
on where the users are focused and what they are
missing. I feel more well equipped to speak to teams
with confidence about what our users saw and
didn’t see.

Carri Craver, Fossil, Inc., USA

Visualizations generated from eye-tracking software can be used to tell a
story about the findings to the user experience team and executive
management. Gaze plots can help non-researchers quickly understand the
visual hierarchy of an interface and make informed decisions about how to
optimize the placement of screen elements.

Eye tracking is often used to further emphasize findings. For example, to
illustrate the cause of a task failure in a usability test, a heat map can show
“cold” regions indicating that users were not looking at an element that
would have helped them. It can also exemplify “hot” screen elements that
distracted users from completing their tasks more efficiently.

<!-- PDF_VISUAL: p0043-01 -->

Carri Craver (Fossil, Inc., USA) says live observation lets her speak with confidence about “what our users saw and didn’t see.” The native quote also distinguishes eye tracking from analytics, A/B testing and non-eye-tracking usability tests. The shaded quote has no bitmap-only labels.

<!-- PDF_PAGE: 44 -->

# PDF p. 44

Data from eye tracking can be very useful in supporting other evidence from a usability test. In one study, we were concerned about the placement of an important link on the home page. In the scenario where that link would have been appropriate, no one chose it. While I could have intuited that placement was the problem, having gaze plots to confirm that people just didn't look at that part of the screen when trying to do the task certainly helped convince the client to move the link.

Janice (Ginny) Redish, President of Redish &amp; Associates, Inc. author of Letting Go of the Words-Writing Web Content that Works, 2nd edition, 2012.

## Gaining Insights from Eye Gaze

In  nearly  all  cases,  the  user  experience  of  digital  interfaces  is  driven  by visual  output.  These  days,  user  experience  designers  are  creating  visual content  for  everything  from  wall-mounted  displays  to  laptops  to  mobile devices. Our  visual  field  is  constantly  being  bombarded  by  many  concurrent stimuli (as shown in the example in Figure 1.18). We are overloaded and overwhelmed by visual information, and we constantly resort to prioritizing what  we  pay  attention  to. To  measure  the  effectiveness of content, researchers  need  to  determine  what  users  are  looking  at  and  what  they choose or do not choose to engage with.

<!-- PDF_PAGE: 45 -->

# PDF p. 45

<!-- PDF_VISUAL: p0045-01 -->

The Finish Line retail page is covered with gaze circles and paths in many colors. Tracks overlap across the merchandise, promotions, navigation and lower page content. The figure’s caption is on physical PDF page 46.

[Original crop no Drive](https://drive.google.com/file/d/1_-TcbvXTHEZM6GXzxrRdwAyqBZvZoQZM/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0045-01.png`

<!-- PDF_PAGE: 46 -->

# PDF p. 46

FIGURE 1.18  Many visual elements on the Finish Line website compete
for attention.

See Where People Looked, Not Where They
Think They Looked

In trying to understand what users pay attention to, we cannot always rely
on the participants to accurately tell us. Participants are terrible at self-
reporting where they looked. For the most part, this is due to our eyes often
moving involuntarily and the limits of our short-term memory. Guan et al.
(2006) measured the extent to which participants did not discuss elements
that they in fact visually attended to. They labeled these as omissions.
Participants had omissions 47% of the time, meaning that almost half of the
time they did not mention elements that they looked at.

Omissions may occur because participants forget about seeing the
elements, or perhaps simply because they just do not think or care to
mention them (Albert & Tedesco, 2010). It should go without saying that a
researcher cannot simply ask a participant if they noticed a certain on-
screen element. This action draws the participant’s attention directly toward
something that they may or may not have originally seen. This inherently
and irreversibly biases the participant, and no confident answer can be
obtained. Eye tracking provides an objective running commentary of where
the individual looks without any need for participants to verbalize what they
have seen.

Determining the Effectiveness of a Visual
Hierarchy

As mentioned earlier, the visual hierarchy of an interface dictates what a
user will pay attention to and when. A well-designed interface directs the
user’s attention to specific areas that the designer intended (as shown in the
example in Figure 1.19). An interface that lacks a clear visual hierarchy (as
shown in the example in Figure 1.20) will often result in erratic scan
patterns and does not effectively guide the user to any specific content. This

<!-- PDF_PAGE: 47 -->

# PDF p. 47

sequence of visualizations can be critical for both the usability of a system
and consumption of content.

<!-- PDF_PAGE: 48 -->

# PDF p. 48

FIGURE 1.19 This user quickly noticed and fixated the current promotions at Macy's. Macy's goal of getting its website visitors to notice promotions is easily validated through the use of eye tracking. Combined with web analytics, these data offer a clear understanding of what visitors initially notice, what holds their attention, and ultimately whether by looking at an element they decide to click or not.

<!-- PDF_VISUAL: p0048-01 -->

The Macy’s page shows “See it. Love it. Save.” in a large orange promotion block and “HOME SALE” at right. Yellow fixation points are concentrated on promotional content, including the large central promotion and lower offer strip.

[Original crop no Drive](https://drive.google.com/file/d/12wQXFSdSK-1nfa1cljkftlQueEaL8N5p/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0048-01.png`

<!-- PDF_PAGE: 49 -->

# PDF p. 49

FIGURE 1.20  Ralph Lauren’s temporary homepage related to the 2012
Summer Olympics centers on a portrait of the U.S. Olympic team. The
brightly colored and centrally located flag is immediately noticed by all
participants and receives the highest amount of fixations. However, only one
participant read the statement under the flag that explains that Ralph Lauren
designed all of the team’s uniforms.

As most UX designers already know, users will spend very little time on
a web page. Jakob Nielsen’s (2011) guidance on this is that “to gain several

<!-- PDF_VISUAL: p0049-01 -->

On the Ralph Lauren Olympic-team homepage, the central U.S. flag sits inside the hottest gaze region. The “THE SPORT OF SUMMER” heading and surrounding figures or thumbnails show other distinct hotspots.

[Original crop no Drive](https://drive.google.com/file/d/16T91dFG48jOX-XDqhQQKM17gs4BUV7Mw/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0049-01.png`

<!-- PDF_PAGE: 50 -->

# PDF p. 50

minutes of user attention, you must clearly communicate your value
proposition within 10 seconds.”

This is absolutely critical if this is a user’s first visit to your website (as
demonstrated in Figure 1.21). Within a few seconds, the user needs to
answer the following questions:

■ Whose website is this?
■ What is it about?
■ What can I do here?
■ Do I want to continue exploring it?

<!-- PDF_PAGE: 51 -->

# PDF p. 51

FIGURE 1.21  Within about 10 seconds, users unfamiliar with Ben Gurion
University quickly identified the organization and its key initiatives. First
time visitors to the Ben Gurion University website often know very little
about the organization. Eye tracking revealed that most users fixated the
university logo first and then scanned over the current key initiatives,
events, and eventually down to the area about the organization within the
first 10 seconds.

<!-- PDF_VISUAL: p0051-01 -->

Ben-Gurion University’s logo is overlaid by an intense hotspot near the top left. Additional hotspots follow the “Reaching out” banner, the central stack of current items, and the right-side site content. Lower page items receive fewer hot patches.

[Original crop no Drive](https://drive.google.com/file/d/1qRmKk1OLyR4C-C0Rc4Uj1K_HPhskkLzu/view?usp=drivesdk) `Imagens/eye-tracking-in-user-experience-design/p0051-01.png`

<!-- PDF_PAGE: 52 -->

# PDF p. 52

convio The visual hierarchy of the site is critical to quickly guiding the user's eyes to these key pieces of information.

## Conclusion

Eye  tracking  has  come  a  very  long  way  from  its  earliest  years  of  being highly  invasive  for  users  and  extremely  complex  to  use,  to  a  nearly unobtrusive and researcher-friendly technology. The last 10 years have been a golden age for eye tracking in user research. Eye trackers are now being widely used to understand how users interact with  a  variety  of  devices  and  software  from  websites  to  video  games (discussed  further  in  Chapter  11).  They  can  also  be  used  to  gain  deeper insights into how certain audience groups view and interact with interfaces differently, and help researchers identify and address issues that affect the usability of their products. The chapters that follow provide a more in-depth exploration of how eye tracking is  used  in  the  UX  field  at  large.  The  fundamental  capabilities  of eye-tracking  hardware  and  software  are  the  same  and  provide  a  highly accurate, objective understanding of the patterns of eye movement and what grabs and sustains the user's attention.

## Acknowledgments

Thank you to Chris Lankford (Eyetellect) and Jon West (LC Technologies) for helpful feedback on an earlier version of this chapter.

## References

1. Albert W, Tedesco D. Reliability of self-reported awareness measures based on eye tracking. Journal of Usability Studies . 2010;5(2):50-64.
2. Duchowski AT. Eye Tracking Methodology: Theory &amp; Practice . second ed. London: Springer-Verlag; 2007.
3. Guan Z, Lee S, Cuddihy E, Ramey J. The validity of the stimulated retrospective think-aloud method as measured by eye tracking. In:

<!-- PDF_PAGE: 53 -->

# PDF p. 53

Grinter R, Rodden T, Aoki P, Cutrell E, Jeffries R, Olson G, eds.
Proceedings of the SIGCHI Conference on Human Factors in
Computing Systems. New York: ACM Press; 2006:1253–1262.
4. Jacob RJK, Karn KS. Eye Tracking in human-computer interaction

and usability research: ready to deliver the promises. In: Radach R,
Hyona J, Deubel H, eds. The mind’s eye: Cognitive and Applied
Aspects of eye Movement Research. Boston: North-
Holland/Elsevier; 2003:573–605.
5. Nielsen J. How long do users stay on web pages? Alertbox 2011;

[blog], September 12, 2011. Available at
http://www.nngroup.com/articles/ how-long-do-users-stay-on-web-
pages; 2011; (Accessed: 1 July 2013).
6. Rayner K. Eye movements in reading and information processing:

20 years of research. Psychol Bull. 1998;124(3):372.
7. Tobii Technology. An Introduction to Eye Tracking and Tobii Eye

Trackers. 2010; Whitepaper.

OceanofPDF.com
