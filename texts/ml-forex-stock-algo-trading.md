Machine Learning for Forex and Stock analysis and algorithmic trading
=====================================================================

This is the lecture notes for the [YouTube playlist](https://www.youtube.com/playlist?list=PLQVvvaa0QuDe6ZBtkCNWNUbdaBo2vA4RO)


## Lecture 01. Machine Learning and Pattern Recognition for Algorithmic Forex and Stock Trading: Intro

Source: [Machine Learning and Pattern Recognition for Algorithmic Forex and Stock Trading: Intro](https://www.youtube.com/watch?v=v_L9jR8P-54&list=PLQVvvaa0QuDe6ZBtkCNWNUbdaBo2vA4RO&index=1)
Link in description: [Machine Learning and Pattern Recognition for Algorithmic Forex and Stock Trading](https://pythonprogramming.net/machine-learning-pattern-recognition-algorithmic-forex-stock-trading/)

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


## Lecture 02
## Lecture 03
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
