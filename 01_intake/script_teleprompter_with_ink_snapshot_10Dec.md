###  **You: Hey\! Welcome to Voltai. Come on in.**

**\[**Thanks for having us\! What’s Voltai been up to?\]

We’ve been building towards hardware superintelligence. 

Getting there means inventing new tools designed for superintelligence. 

First thing we cracked is scaling formal methods for silicon design.

\[Why is this problem important?\]

Right now, the entire AI race is bottlenecked by chips. 

Companies spend more time verifying a chip than designing it. 

Personally, If we don't solve this problem, we are literally stalling AI progress.

*\[How do people verify silicon today?\]*

For functional correctness, mostly simulation. 

Big teams write a bunch of test cases.

But if nobody wrote the vector that hits the bug, you’d never discover the bug until it's too late.

*\[What’s a better way?\]*

In theory, formal methods, which is the same technique used to solve AI Math problems.

What formal gives is a mathematical proof that a property holds for every input. 

Or you get the exact stimulus that shows a bug.

*\[So why isn’t everyone building chips using formal?\]*

Because traditional formal doesn't scale to large designs. 

\[So how to do scale formal for chips?\]

Im glad you asked. 

This is the problem we've been obsessing over and we built **bitlevel**, 

Bitlevel is a formal-powered verification suite.

**\[**Wait, can you tell me more?\]

**Current formal techniques break on AI chips in three very specific ways**

1\. **Depth**. 

Bounded formal techniques hit a wall at too-shallow depths, while simulation is just not thorough. Bitlevel equips agents with hybrid simulation-formal to find the deep, subtle bugs that both simulation and traditional formal leave behind. 

2\. **Computational datapaths**. 

Traditional solvers choke on Arithmetic-heavy datapaths.

With bitlevel, sub-agents prove the properties in lean about the actual RTL, written in the standard specification language that engineers already use.

3\. **Liveness**.

This has been one of the most notorious problems to solve in formal. 

Safety properties prove nothing bad ever happens while

Liveness properties proves something good eventually happens

This helps with deadlocks, livelocks, or starvation. 

And in bitlevel liveness scales as well as safety doe. 

**\[**So is bitlevel a research project?\] 

it's actually used in production right now at top semiconductor companies designing CPUs, GPUs, networking, custom silicon and even hyperscalars. 

\[What does bitlevel do for these companies? \]

Recently with a customer we found ten bugs on a signed-off design, which then needed an ECO. 

In another one, we root-caused a post-silicon bug in a week which the customer’s team tried debugging for months. 

On a design, Bitlevel found a bug at a million cycles deep. 

We also got unbounded proofs that their internal formal teams hadn’t achieved before.

\[There’s a lot of talk about AI doing chip design, where do you see the challenge?\]

AI is getting better at designing chips as it’s getting better at many generation tasks.

Then the bottleneck is shifting to can we get scaleable, sound, mathematical proofs to validate the generated design.

With bitlevel were taking the first big step towards enabling AI generated silicon design. 

\[Who is Voltai?\]

Voltai is a team of passionate people \- we have professors who built the foundations in the industry like ic3, murphi, symbolic model checking.

We have researchers from stanford and olympiad medalists. 

If youre interested in solving hardware superintelligence \- you know where to find us. 

\<voltai logo in the sky\>

Depth

Comp DP:

![][image1]

Formal doesnt scale: 

![][image2] 

Depth: 

![][image3]

Formal v simulation

![][image4]

Better visual: ![][image5]source link:  [https\://drive.google.com/file/d/1oMZrLtZGP98\_97a7kT94AKXIE4yoRD8d/view?usp=sharing](https://drive.google.com/file/d/1oMZrLtZGP98_97a7kT94AKXIE4yoRD8d/view?usp=sharing) 

Team option 1: 

![][image6] 

Launch blog: 

Other visual ideas:

![][image7]

![][image8]

![][image9]

![Depth sketch: clock cycles 0 to 3,000, a wall at 30 where most tools stop, the bug at 3,000, and a wavy simulation line steered into it][image10]