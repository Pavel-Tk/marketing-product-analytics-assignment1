# **15.819 Marketing & Product Analytics** **Assignment 1**

**Submit a PDF via Canvas. We recommend using a Markdown/Quarto notebook.**  
**This assignment has two parts. Make sure you scroll down to Part 2 also.**

# **Part 1: Measuring effectiveness of marketing tactics for an auto manufacturer**

## **Question 1.1**

Estimate the average treatment effect of the competitive test drive treatment on the probability of purchase. Is it statistically significant? Explain. (To answer this question please refer to \[[HTML LINK\]](https://www.dropbox.com/s/52czrdxz5g5geon/Assignment%201%20Part%201%20notes.html?dl=0))

## **Question 1.2**

Using the "auto\_field\_experiment\_adv.tsv" data [here](https://studio.mitx.mit.edu/assets/courseware/v1/032f06070b882ad3714d893f55536c4d/asset-v1:MITx+15.841r_3+2019_Spring+type@asset+block/auto_field_experiment_adv.tsv) (load this into R), estimate the average treatment effect of the competitive advisor treatment on the probability of purchase. Is it statistically significant? Explain. (For question 1.2, you will need to re-adapt the code found here: [RMD Notebook](https://www.dropbox.com/s/01jcwbijv8wkys1/Assignment%201%20Part%201%20notes.Rmd?dl=0).) 

## **Question 1.3**

Using the "auto\_field\_experiment\_drive.tsv" data provided [here](https://studio.mitx.mit.edu/assets/courseware/v1/c4b16a1e3da063880ec1cdb0d81ca438/asset-v1:MITx+15.841r_3+2019_Spring+type@asset+block/auto_field_experiment_drive.tsv) (this was the input dataset used to answer Question 1 above), estimate the average treatment effect of the competitive test drive treatment on consumer trust. You might consider making an additional variable that represents the difference between 'trust\_pre' and 'trust'. Is this treatment effect statistically and practically significant? Explain.  (For question 1.3, you will need to re-adapt the code found here: [RMD Notebook](https://www.dropbox.com/s/01jcwbijv8wkys1/Assignment%201%20Part%201%20notes.Rmd?dl=0).) 

## **Question 1.4**

Typical profit margins are 9% for the automobile manufacturer in this experimental study, and the average price of a new car sold by this auto manufacturer was $28,400. At what price (cost) per consumer does the competitive test drive make us a profit?

Analyze whether you think this price/consumer is reasonable, laying out your assumptions of the costs of implementing and maintaining a competitive test drive program at a particular dealership (consider fixed & variable costs).

What factors would impact the return on investment (ROI) of the competitive test drive program?

# **Part 2: Planning a Facebook experiment via power analysis**

**Note:** Before tackling the questions below, first take a look at the notebook ([html](https://www.dropbox.com/s/mdhp8qweff636o1/Assignment%201%20Part%202%20notes.html?dl=0), [editable Rmd](https://www.dropbox.com/s/utnhnrird71y349/Assignment%201%20Part%202%20notes.Rmd?dl=0)). Then download an updated version of the pseudo Facebook dataset [here](https://studio.mitx.mit.edu/assets/courseware/v1/061645853592e38aa2fc0fe5dd136ec1/asset-v1:MITx+15.841r_3+2019_Spring+type@asset+block/pseudo_facebook_pre_post.tsv), which you will need to load into R to answer the questions below.

## **Question 2.1: Power**

a. How large of a sample would we need to detect an ATE of 1 mobile like with 90% power? (This is also an approximately 1% relative change.) State this in terms of N per condition with equally sized treatment and control groups. 

b. How does this change depend on whether we look at overall likes rather than only likes on mobile (where this change is being made)? State this in terms of the power we would have for the same sample size (that is, fix n \= result from Question 2.1a, and let R determine power for overall likes). 

c. Are there any disadvantages of only looking at effects on *mobile* likes, rather than all likes?

d. For Facebook, such an experiment might be easy to run. How would this be different for a smaller company running a less widely used product? Comment on how that should affect your strategy as a product manager or growth hacker.

## **Question 2.2: Increasing precision & power**

In this version of the data set, we also have a second measurement of mobile likes from a later period ('mobile\_likes\_post'). That is, all the other variables are measured for period 0, while this is measured for period 1\. In the context of an experiment, the other variables are "pre-treatment" variables, while this is our outcome. We will now assess how much such pre-treatment data can improve power. 

a. First, repeat our basic power analysis with this new post-treatment variable ('mobile\_likes\_post'), noting that it has a similar distribution and so the power calculations are quite similar. In particular, how large of a sample would we need to have to detect an ATE of 1 mobile like for 'mobile\_likes\_post' with 90% power? State this in terms of N per condition.

b. How does this change if we use a difference score, such as mobile\_likes\_post – mobile\_likes rather than just mobile\_likes\_post as our outcome? In particular, what sample size would be needed for 90% power for the same ATE with this modified outcome?

c. Does looking at average treatment effects for mobile\_likes\_post match our goals? How might we change this choice of outcome to better match what we care about?

d. *Extra Credit*. How much of an improvement in power is possible using a more complex model for mobile\_likes\_post? You could try using a predictive model (say, a regression) to get predicted values for mobile\_likes\_post.

## **Question 2.3**

In a couple of sentences, describe how generative AI tools (e.g., OpenAI’s ChatGPT or Anthropic’s Claude) were used to complete this assignment. Note: No matter how you respond, the grading of the above questions will be unaffected. This question is for pedagogical purposes.