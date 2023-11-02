Machine Learning for Forex and Stock analysis and algorithmic trading
=====================================================================

This is the lecture notes for the [YouTube playlist](https://www.youtube.com/playlist?list=PLQVvvaa0QuDe6ZBtkCNWNUbdaBo2vA4RO)


## Lecture 01. Machine Learning and Pattern Recognition for Algorithmic Forex and Stock Trading: Intro

Source: [Machine Learning and Pattern Recognition for Algorithmic Forex and Stock Trading: Intro](https://www.youtube.com/watch?v=v_L9jR8P-54&list=PLQVvvaa0QuDe6ZBtkCNWNUbdaBo2vA4RO&index=1)

Link in video's description: [Machine Learning and Pattern Recognition for Algorithmic Forex and Stock Trading](https://pythonprogramming.net/machine-learning-pattern-recognition-algorithmic-forex-stock-trading/)

Hello and welcome to my tutorial on machine learning and programming for the use of Forex or stock trading and analysis with the programming.

We're going to be using the Python programming language specifically Python 2.7. We're gonna be using Python mainly for its user-friendliness plus it's my programming language of choice, but it also makes a good teaching programming language. 

The purpose of the series is to teach you some of the principles to machine learning backtesting statistical analysis and some programming, not to influence your trading decisions. This is my verbal legal statement. This video series is for educational purposes only, and is not an offer or suggestion to deal with any financial markets. How you use this information is completely your responsibility, and I'm not to be held liable. okay, sounds good.

Our goal here is to use very basic machine learning principles to locate actionable trading rules within stocks or Forex. Now I say basic for two reasons.

One, I'm gonna do my best to keep things purposely pretty basic, both mathematicians and stock traders alike. Tend to use big words to purposely make things sound more special than they really are, or maybe make themselves feel better, uh-huh. You're not gonna really find any tie here or at least I'm gonna do my best to keep it simple. 

Two, we're going to be doing most of these things by hand. The idea here is to help you all grow in all of those fields mentioned above. There's plenty of pre-made packages for things like support vector machines and neural networks. The problem here, in my opinion, is this doesn't actually teach you anything and it leaves no room for innovation.

Now, using basic machine learning principles to find the algorithm, that's going to be our first step, and that's usually the step most people finish on whether or not they use machine learning. The next question is **not only to backtest** the algorithm you've found, what's actually gonna end up happening is we're gonna wind up with a quote-unquote "live trading algorithm", which basically means it's going to **change over time**, it will be a **dynamic algorithm**.

We're also going to do the next, in my opinion, very important step. That's **the backtest** that method that was **used to find that algorithm**. So what I mean by this is the following. It's with statistical certainty that if you look at a data set that you can find the best fit line, right? That's nothing special. We see this all the time when someone said: "hey look what I found! You know, here's this back tested strategy and it makes X amount of money!" That's no good, right?

The true test is the **forward test**, the test on unseen and unaccounted for data. Therefore, if you've created a sort of quote-unquote algorithm to define or derive the best trading strategy, then that algorithm used to **find** that strategy, right? The **method** to find that strategy must also have worked in the past against its quote unquote theoretical or actual literal future results, right? So you should also test that strategy against data you've in theory not seen, so you can't actually backtest that method itself.  And this is basically to decide whether or not it would have worked to use that method in the past to find an algorithm that you would have also done some back testing on. Anyway, if you're just looking at the data set you found the best algo for that, you know, including the backtesting, that's really cheating, and the likelihood of that algorithm continuing app out in the future is statistically unfavorable.

So, now that we've swallowed that pill, let's go ahead and get all the tools and things that we'll need to do this. So first we are on `sentdex.com`, which is my website, and all we're here for mostly is a file. I do suggest you guys take a peek around, but that's not what we're here for, I'm not trying to sell you all anything.

What we're going to look for is the zip file. I've got two files located within that zip file and to find that you're gonna go to `sentdex.com/GBPUSD.zip`, hit enter and that should download a zip file and that zip file is going to contain two files within it. And these are the two files that you'll find: the first files `GBPUSD` Forex ratio for one day (`GBPUSD1d.txt`), and the other file the `GBPUSD` ratio for one month (`GBPUSD1m.txt`). Obviously you are need to extract this. Once you've extracted it you can open up either of these, so, open this one, and you'll find yourself looking at one day is worth a forex data. I didn't cheat you guys or give you guys nothing to work with. This is actually, as you can see, 62Mb of data. It's bid-ask tick data for this Forex ratio, so it's pretty good data to train on to start with. The next file is a one month of the month May, so you've got a now, you've got a month's worth which is, actually, just over one point one point six million lines here so a lot of lines to work with and a lot of data to work with. So it should be pretty fun to use them. The reason why I split them up is every time we're trying to work with, at least, develop this program using only you know hundred thousand lines versus one million lines is gonna make a sizable difference so that's why we're gonna do it that way.

Now back to all the other things that we need. We're going to need a few more things just besides this Forex data, of course. And I also want to stress that even though we are using Forex data, you can do these principles that we're going to go through, can be used obviously for stocks as well. So don't feel like if you're looking to do this with stocks that this isn't going to work out for you.

Now the next most important thing are quite possibly more important than even the tick data is that we go ahead and get `Python` and we're gonna be looking for the `Python 2.7`. So to get `Python` go to `python.org`, then go to download and what you're gonna want to download is not `3.3`, you want `2.7.5` and depending on what operating system you have is gonna be what you download. If you do have a 64-bit operating system I highly suggest that you download the 64-bit version of `Python`. 

Next we have `matplotlib`. It is also... well first you get there with `matplotlib.org` then you will go well it used to be up here but I guess they've moved it on me right here downloads, and then here you get the downloader and again you're gonna want to match the download of what version of `Python` you downloaded or your `Windows`. Again, I recommend 64-bit if you have a 64-bit system on. If you did download a 64-bit `Python` you **must**.

Subsequently, you're also going to need `numpy`. Now if you followed my rules and you've got a 64-bit version of `Python` maybe you're wondering why you get a 64-bit version of `Python` I've said this quite a few and/or quite a few times in most of my videos. The reason you get 64-bit verses 32-bit is because 64-bit has no memory limit... well, it has one but it's huge. 32-bit programs and applications are limited to 2gb of RAM usage maximum. So naturally if you have a relatively large file sizes you're gonna max out that 2Gb of RAM pretty easily. That's why I recommend 64. But you'll be able to get through this entire tutorial series and you'll even be able to do some pretty cool stuff even with that two gigabyte limit so don't run away if that's you.

So if you did do that the next thing we need is `numpy`. What `Python` allows us to do is program. `matplotlib` is a package that works with `Python` that allows us to do graphing. And `numpy` is a helpful little tool for doing mathematical calculations. To get `numpy` if you followed everything up to this point and you do have 64-bit, you're going to need to go to this link here. I'll put all these links in the description especially this one, so it's harder to find or at least read (`http://www.lfd.uci.net/~gohike/pythonlibs`, not working now). What we want here and what this website is is it's a bunch of 64 that's a bunch of installers and it just includes 64-bit versions of a lot of packages that don't naturally or natively offer 64-bit installers so a good example of this is `numpy` which find here I use a `Ctrl-F` and type out `numpy` it's about halfway down the page, and again there is the installers here. If you do have only windows like a 32-bit you can also use the install link here or you can go to like `sourceforge.net`, I believe, and you can get the other `numpy` source code or the Installer depending on what kind of computer you're on.

So obviously, you know, if you've got like a Mac or something or if you're on like a Linux distribution something like that you can get in whatever but in the end just make sure you've got `Python 2.7`, `matplotlib` and `numpy`. When you're all done and you've installed all of these things you should be able to go to your _Start bar_ and pull up the python command line. It'll probably be black and not like this but you can customize it so that's just why mine's white. Anyway you should be able to type these following things:

    import matplotlib
    import numpy

If you can't do those two things like if you go import and you actually spell a `numpy` right but this and you get this something has gone wrong so if you're having any trouble installing or you've got some sort of error going on feel free to post a comment below and I'll try to help you guys out.

So that's going to conclude the introduction to what we're going to be getting into and hopefully you guys are excited and as always thanks for watching thanks for your support your subscriptions and it's all next time.


### From pythonprogramming.net tutorial start page

Machine learning in any form, including pattern recognition, has of course many uses from voice and facial recognition to medical research. In this case, our question is whether or not we can use pattern recognition to reference previous situations that were similar in pattern. If we can do that, can we then make trades based on what we know happened with those patterns in the past and actually make a profit?

To do this, we're going to completely code everything ourselves. If you happen to enjoy this topic, the next step would be to look into GPU acceleration or threading. We're only going to need [Matplotlib](https://pythonprogramming.net/matplotlib-python-3-basics-tutorial/) (for data visualization) and some **NumPy** (for number crunching), and the rest is up to us.

Python is naturally a single-threaded language, meaning each script will only use a single cpu (usually this means it uses a single cpu core, and sometimes even just half or a quarter, or worse, of that core).

This is why programs in Python may take a while to computer something, yet your processing might only be 5% and RAM 10%.

To learn more about threading, you can view the [threading tutorial](https://pythonprogramming.net/threading-tutorial-python/) on this site.

The easiest way to get these modules nowadays is to use pip install.

_Don't know what pip is or how to install modules?_

**Pip** is probably the easiest way to install packages. Once you install Python, you should be able to open your command prompt, like cmd.exe on windows, or bash on linux, and type:

    pip install numpy
    pip install matplotlib

Having trouble still? No problem, there's a tutorial for that: [pip install Python modules tutorial](https://pythonprogramming.net/using-pip-install-for-python-modules/).

If you're still having trouble, feel free to contact us, using the contact in the footer of this website.

Finally, you will need: [Forex Tick Dataset For This Tutorial](https://pythonprogramming.net/static/downloads/forex-hft-pattern-recognition/GBPUSD.zip)

The plan is to take a group of prices in a time frame, and convert them to percent change in an effort to normalize the data. Let's say we take 50 consecutive price points for the sake of explanation. What we'll do is map this pattern into memory, move forward one price point, and re-map the pattern. For each pattern that we map into memory, we then want to leap forward a bit, say, 10 price points, and log where the price is at that point. We then map this "outcome" to the pattern and continue. Every pattern has its result.

Next, we take the current pattern, and compare it to all previous patterns. What we'll do is compare the percent similarity to all previous patterns. If their percent similarity is more than a certain threshold, then we're going to consider it. From here, maybe we have 20-30 comparable patterns from history. With these similar patterns, we can then aggregate all of their outcomes, and come up with an estimated "average" outcome. With that average outcome, if it is very favorable, then we might initiate a buy. If the outcome is not favorable, maybe we sell, or short.

For visualization, here's an example: [pattern recognition tutorial](https://pythonprogramming.net/static/images/forex-pattern-recognition/machine-learning-algorithmic-trading-example.png)

In the above example, the predicted average pattern is to go up, so we might initiate a buy.

This series will not end with you having any sort of get-rich-quick algorithm. There are a few known bugs with this program, and the chances of you being able to execute trades fast enough with this tick data is unlikely, unless you are a bank. The goal here is to show you just how easy and basic pattern recognition is. As long as you have some basic Python programming knowledge, you should be able to follow along.

The next tutorial: [Quick look at our data](https://pythonprogramming.net/pattern-recognition-dataset/?completed=/machine-learning-pattern-recognition-algorithmic-forex-stock-trading/)


## Lecture 02. Quick look at our Data: Machine learning for Stocks and Forex Technical Analysis

In this video, we are looking at and displaying the data that we are working with, and matplotlib.

Source: [Machine Learning and Pattern Recognition for Algorithmic Forex and Stock Trading: Intro](https://youtu.be/cExOVprMlQg?list=PLQVvvaa0QuDe6ZBtkCNWNUbdaBo2vA4RO&index=1)

Tutorial page: [Quick Look at our Data](https://pythonprogramming.net/pattern-recognition-dataset/?completed=/machine-learning-pattern-recognition-algorithmic-forex-stock-trading/)

Hello and welcome to part two of machine learning and pattern recognition for use with stocks and forex trading. Now you might not realize it, but you've actually just made a huge accomplishment already, and that's that you're viewing part two.

You look at a lot of series on the internet especially tougher ones. It's usually at least a 25-40 percent drop off between part 1 and part 2, right, so you've already taken the initiative and you're already ahead and probably what's going to turn out to be of at least 25% of everyone else. So congratulations on being serious! If you continue devoting some time, soon you'll be in that top 1 to 5% and you'll have some cool new skills. 

Also to give you a bit of a teaser: you're only just a few videos away from coding pattern recognition. They'd find something like this: this blue line is the patterning question and all these other lines are historical patterns that followed a closed pattern to this one and then what we'll end up doing is predicting the future results based on these past pattern results. Definitely something to be looking forward to, that's really only a few videos away.

The first thing that we really want to do is going to plot out the data that we have, so we can actually see what we're working with and see what our goals are.

Also be useful just to get comfortable with `matplotlib` we're going to be using at. So what we're going to run through is: opening up this data and looking at the data that we have first.

So we're going to need a few imports and that's going to be:

    import matplotlib

and then we're going to go ahead and import some other stuff even though we've imported the
full `matplotlib` we also want to import various things as specific things, so we're also going to do:

    import matplotlib.pyplot as plt
    import matplotlib.ticker as mticker
    import matplotlib dates as mdates

Finally we're going to 

    import numpy as np

Now we're going to do a function is going to be `graphRawFX()` and under here we're going to have a numpy open up this text file and create numpy array for us. So we're going to say:

    date, bid, ask = np.loadtxt('GBPUSD1d.txt', unpack=True, delimiter=','
                                converters={0: mdates.strpdate2num('%Y%m%d%H%M%S')})

This is going to load up any text file you have. It can also do arrays even though it is called `loadtxt()` and the text we want to load up is going to be `GBPUSD1d.txt`. So if you got those files that I got or you got you can download from `sentdex.com`. If you take the zip, unzip it and there's two there should be two text files in there, one is `GBPUSD` one day and one is `GBPUSD` one month. Make sure both of those text files are in the same directory as this script. So not to folder the both text files. So if you just have the folder it's not going to find it, so you would need to put the folder in front. so just keep that in mind. I'm going to say `unpack=True`, and the delimiter of this file is a comma, and the converters (this is so we can convert a datestamp to plotting dates) and that's going to be the zeroth element, so the first element in there, and so let me just pull up the file real quick. This is our gbp/usd one day text file so you've got the datestamp and then bid-ask and here we can see year and then `05` is the month, `01` is the day and then hours minutes seconds. So we come back over here and our converters is going to be the zeroth element, wow do we want to convert this? use `mdates` and then we're going to use `strpdate2num` so strip date to num, and then in parentheses you give it the format that this is in, and you do it with percent and then a character that denotes whatever that is. So first we'll do `%Y` that's for a full year, then we do `%m%d`, so: month, day in number format; then `%H` for hours, `%M%S`. That's the whole thing. If you've had dashes or something in a date you would also put those in there, but again, we don't really have that it's just a straight stamp. So that's the conversion that we must make.

And come down here.. now the next thing we want to do is plot this: so we're going to define the figure that we're going to plot on and our figsize will be ten by seven:

    fig = plt.figure(figsize(10,7))

Next, we're going to do a `ax1` equals `plt.subplot2grid()`, and within here the grid we'll make is just a forty, forty, size we'll start the plot at the zero, zero, rawspan for 40, and colspan also equal forty:

    ax1 = plt.subplot2grid((40, 40), (0, 0), rowspan=40, colspan=40)

If I'm going too fast at this point for you guys as far as defining how to make this chart then I highly suggest you check out the Python charting tutorial. I've got a whole series on all this stuff and it goes and way further depth than this. So if you do feel like you're lost, I highly suggest watch that, otherwise just kind of copy what I'm doing because honestly this part is not the main part of this series. We are just trying to display the data and we will continue displaying data. But this isn't really integral to the entire understanding of machine learning.

The next thing we want to do is to plot a date and bid:

    ax1.plot(date, bid)

Then also we want to plot the date, ask:

    ax1.plot(date, ask)

Then what we want to do is format the x-axis so it's in like date format, right? So:

    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d %H:%M:%S'))


Date format: now you can choose anything you want so let's make this date a little bit prettier than it wasn't on the first time around, so: `%Y-%m-%d %H:%M:%S`.

Next the other thing we're going to do is:

    plt.grid(True)

and

    plt.show()

It's going to be kind of an ugly looking x- and y-axes ticks but you'll get what I'm saying in a minute so let's just bring this up and so run it, after you've saved of course.

It should pop up for you guys now and here is the data. There's a couple of things that are just kind of ugly about this data, right? You've got the date stamps are kind of running over each other, and the values over here are kind of being like converted because they have a lot of zeros and stick data and this data goes way past a pip, right? I think it goes to places past a typical pip.

Anyway this is our data, this is a one day of bid-ask tick data. The only really thing I wanted you guys to see is that it's, you know, we've got a fairly volatile day and overall at least on this day the data is rising but I believe in overall, true overall, we could bring up that data and I believe overall and for the month of May it was actually falling.

I got this error because it never we misspelled date formatter... Anyway that's the basic chart, that's the basic data that we're going to be dealing with and one of the interesting things about bid-ask... let me bring it back up again real quick... as you can see, the **gap** or this what's known as a **spread** and you can almost see pretty much every time the spread gets wide right it's either going to fall or go up right? Volatility is pretty much attracted to that spread which makes sense.

If more people like less people are willing to sell and that gap starts why not well it's probably the case that the stuff is going to go up or down same thing when it's crunches up right like here you've got scrunch up and like there's really no gap here because everyone's like chasing it, right? So there's also some pretty cool stuff that you can do with spread. However, we're not really going to be dealing with spread at least in the initial videos, we're going to be dealing with price change but the option is there for spread. In the next video I'm going to show you one more thing about spread and then we're actually going to continue on moving away from spread or at least moving without spread. But spread is definitely something you'll want to consider in the future if you do decide to go down this quant trading route.

So anyways that's going to include the second video in the third video let's we're going to at least show you a few more things about charting and we'll put up an interesting graph with spread and then from there we'll begin working on some patterns, setting up those and then the machine recognition of those patterns definitely some cool stuff to look forward to. If you're not subscribed I highly suggest you subscribe. Not going to release the series all at once so they'll just be coming out as I end up making the videos so if you're subscribed you should get something in your email or something that tells you that "hey I've got another video" or you can just keep checking back. Anyway that's going to include the video as always.

Thanks for watching thanks for all the support and subscriptions and until next!


## Lecture 03. Machine Learning and Pattern Recognition for Stocks and Forex Part 3

In this video, we are briefly taking a closer look into the bid-ask spread before diving into pattern recognition.

Source: [Machine Learning and Pattern Recognition for Stocks and Forex Part 3](https://youtu.be/cExOVprMlQg?list=PLQVvvaa0QuDe6ZBtkCNWNUbdaBo2vA4RO&index=1)

Tutorial page: [Basics](https://pythonprogramming.net/forex-algo-pattern-rec-basics/?completed=/pattern-recognition-dataset/)

What's going on guys?! Welcome to part three of machine learning and pattern recognition for use with stock in forex trading, where we left off and we're just graphing up our data. There's a few ugly parts to the data so we're gonna fix those things, and then one more thing I'm going to show you is just another representation of that **spread** because, again, I feel guilty because I'm pretty sure we're gonna leave spread out of this entire series so just want to point out spread to you before we end up going down this really really long path that probably won't ever get back to spreads, so anyway let's go ahead and do some stuff with this plot and then we'll be on our way.

So the first thing that we did really only change we made to just the raw plot, right? I guess, we changed the figure size, and then we did the dates, but we haven't really done anything else. So there's a couple other things that we probably ought to do and just for displaying this kind of tick data, the first thing that we're gonna do is once we've arranged this date. The next thing that I think we ought to do is kind of curve or angle the date so we can go:

    for label in ax1.xaxis.get_ticklabels()
        label.set_rotation(45)  # 45 degrees

Next thing that we really want to do is fix member on the y-axis. How it was like, I don't know, the numbers right? it was doing like a `+1.whatever` we kind of want that to go away since that just looks ugly there's no reason before what we kind of want to see these decimals. So because it does that for us for a good reason, so most of the time you don't really care about really long decimals, but in this case this is one of those times where we do care. So what we're gonna do is do:


    plt.gca().get_yaxis().get_major_formatter().set_useOffset(False)  # turn that to false so it doesn't do that to us

So now let's just see where we are real quick and make sure we didn't do anything wrong or typo. It's highly likely that I type typos it's hard to type and talk. Sure enough I did: I put a comma right here so you'd dot if you were actually following me make sure you put that dot there and I get this stupid air I did that. Now let's try again see if we've got any other errors... Yeah, we didn't! okay so here's what we got right now obviously the dates kind of thing go out there, but again this is really just one day where the data, so doesn't matter too much. Plus if you see down in the bottom right where you cover you can see the time and the value so it's not a huge deal, but I'll show you guys how to fix that just in case you care. So anyway we close out of that that's looking good for now. Let me hit this gonna give me an error... okay so to make space for the bottom what we can do is use this `subplots_adjust()`:

    plt.subplots_adjust(bottom=.23)

Again, that's another thing that's covered pretty well in that other video so it's pretty much all of this stuff so if you want to know more about formatting charts, you can check that out. But again, that's not really the focus of this tutorial since I've already covered it, so I don't want to cover the same stuff especially for the people who have already watched those other videos.

So the last thing I really want to do is show you guys a representation of that spread and so if you did watch the other video, it'll be a lot like how we did volume, right? So what we're gonna do is we're gonna say:

    ax1_2 = ax1.twinx()
    ax1_2.fill_between(date, 0, (ask-bid), facecolor='g', alpha=.3)

And what I wanna fill between? Date first then zero, that's like the minimum that it will fill under and then ask - bid. (Ask price) - (bid price) - otherwise known as the spread.
    
    ax1_2.plot(date, (ask-bid))
    ax1_2.set_ylim(0, 3 * ask.max())

Then we'll just give it a face color of green and an alpha of `0.3`. And that should be it. We show a pretty decent looking chart at this point so save that and run it.

Obviously if you're not totally new to Python to run the function. You gotta type in you know `graphRawFX()` and enter.

Anyways now you can actually see this down here is the spread size basically so you can see some cool stuff with that spread size but anyway just something I wanted to show you guys since we did have bid ask tick data here that you can do with that data.

So anyway we're going to close out of this out. That's going to conclude the third video in the machine learning for Forex and stock trading.

In the next video we're going to start building up our pattern finder, so we're going to go through the text file and start looking for patterns.

As always thanks for watching and thanks for your support of subscriptions and until next.


## Lecture 04
## Lecture 05
## Lecture 06
## Lecture 07
## Lecture 08
## Lecture 09
## Lecture 10
## Lecture 11
## Lecture 12
## Lecture 13
## Lecture 14
## Lecture 15
## Lecture 16
