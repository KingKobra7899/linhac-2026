# Project summary

## Title

Quantifying the Tradeoff between conserving possession and generating high-danger chances.

## Main idea

The main idea is to quantify a conflict that a player should be thinking about when pushing play toward the OZ or in the OZ. Ie, making the high risk high reward or low risk low reward. Do this in two parts per pass attempt

1. identifying "safety" of play
   1. ie model for quantifying odds of pass being completed
   2. based on location of passer, type of pass, manpower
   3. not including location of reception bc not available for failed passes - limitation
2. Identifying "ceiling" of play
   1. based on inherent danger of the recieving location of pass, based on avg xG value at each point
   2. only works for succesful passes

Then come up with a target for each pass that accounts for possession and quality (ie cumulative xG generated in the rest of the possession)

Then use GAM to create a surface relating safety and danger to cumulative xG (for succesful passes only)

analyze the surfacem how much is there a tradeoff, does it say to be risky or to be safe etc

do this using MRS of surface with safety and danger, ie if E = value of surface, we look ad -(dE/dSafety / dE/dDanger), main surface shows the optimal spaces for a player to occupy, this map shows given where a player tends to be, where is it best to change (for the purpsoes fo optimizing E)

apply this to each pass to get expected value of pass given its safety and ceiling

correlate to assists to see if it tracks that
