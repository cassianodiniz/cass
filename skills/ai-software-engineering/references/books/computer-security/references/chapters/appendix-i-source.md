# The Base Rate Fallacy

<!-- PDF_PAGE: 1415 -->

# PDF p. 1415

Appendix I: The Base Rate Fallacy
         I.1 Conditional Probability and Independence
         I.2 Bayes’ Theorem
         I.3 The Base Rate Fallacy Demonstrated
We begin with a review of important results from probability theory, then
demonstrate the base rate fallacy.




                               Page 1415 of 1641

[Original PDF p. 1415 — check-p1415 no Drive](https://drive.google.com/file/d/1Bp_8zVQ4K76K7kUSmShF5SpFN1TjqSn9/view?usp=drivesdk) `Imagens/computer-security/check-p1415.png`

<!-- PDF_PAGE: 1416 -->

# PDF p. 1416

I.1 Conditional Probability and Independence
We often want to know a probability that is conditional on some event. The
effect of the condition is to remove some of the outcomes from the sample
space. For example, what is the probability of getting a sum of 8 on the roll of
two dice if we know that the face of at least one die is an even number? We can
reason as follows. Because one die is even and the sum is even, the second die
must show an even number. Thus, there are three equally likely successful
outcomes: (2, 6), (4, 4), and (6, 2), out of a total set of possibilities of[36 −
(number of events with both faces odd)] = 36 − (3 × 3) = 27. The resulting
probability is

Formally, the conditional probability of an event A, assuming the event B has
occurred, denoted by       is defined as the ratio

                                            Pr[𝐴𝐵]
                               Pr[𝐴|𝐵] =
                                             Pr[𝐵]

where we assume        is not zero.

In our example,              and                        The quantity
encompasses all of those outcomes in which the sum is 8 and at least one die is
even. As we have seen, there are three such outcomes. Thus,
A moment’s thought should convince you that             We can now calculate

                                           1⁄12 1
                              Pr[𝐴|𝐵] =         =
                                            3⁄4   9

This agrees with our previous reasoning.

Two events A and B are called independent if                        It can
easily be seen that if A and B are independent, Pr[𝐴|𝐵] = Pr[𝐴] and

Pr[𝐵|𝐴] = Pr[𝐵].




                                 Page 1416 of 1641

[Original PDF p. 1416 — check-p1416 no Drive](https://drive.google.com/file/d/14BoFGLp0yMb4Q9QhGRpF_tX8fS8iu2gM/view?usp=drivesdk) `Imagens/computer-security/check-p1416.png`

<!-- PDF_PAGE: 1417 -->

# PDF p. 1417

I.2 Bayes’ Theorem

One of the most important results from probability theory is known as Bayes’
theorem. First, we need to state the total probability formula. Given a set of
mutually exclusive events                 such that the union of these events
covers all possible outcomes, and given an arbitrary event A, then it can be
shown that

(I.1)
                                     𝑛

                            Pr[𝐴] = ∑ Pr[𝐴|𝐸𝑖 ] Pr[𝐸𝑖 ]
                                    𝑖=1

Bayes’ theorem may be stated as follows:

(I.2)

                            Pr[𝐴|𝐸𝑖 ]P[𝐸𝑖 ]         Pr[𝐴|𝐸𝑖 ]P[𝐸𝑖 ]
              Pr[𝐸𝑖 |𝐴] =                   =   𝑛
                                Pr[𝐴]
                                                ∑      Pr[𝐴|𝐸𝑗 ]Pr[𝐸𝑗 ]
                                                𝑗=1

Figure I.1a illustrates the concepts of total probability and Bayes’ theorem.

Figure I.1
Illustration of Total Probability and Bayes’ Theorem




                                 Page 1417 of 1641

[Original PDF p. 1417 — check-p1417 no Drive](https://drive.google.com/file/d/1UeKHFShysR9hpXbRa26VjxNAQg9OLOMT/view?usp=drivesdk) `Imagens/computer-security/check-p1417.png`

<!-- PDF_PAGE: 1418 -->

# PDF p. 1418

Bayes’ theorem is used to calculate “posterior odds,” that is, the probability that
something really is the case, given evidence in favor of it. For example, suppose
we are transmitting a sequence of zeroes and ones over a noisy transmission
line. Let S0 and S1 be the events that a zero is sent at a given time and a one is
sent, respectively. Let R0 and R1 be the events that a zero is received and a one
is received. Suppose we know the probabilities of the source, namely Pr[S1] =
𝑝 and Pr[S0] = 1 − 𝑝.Now the line is observed to determine how frequently an
error occurs when a one is sent and when a zero is sent. The following
probabilities are calculated: Pr[R0|S1] = 𝑝𝑎 and Pr[R1|S0] = 𝑝𝑏 .If a zero is
received, we can then calculate the conditional probability of an error, namely
the conditional probability that a one was sent given that a zero was received,
using Bayes’ theorem:

(I.3)

                        Pr[R0|S1]Pr[S1]                    𝑝𝑎 𝑝
 Pr[S1|R0] =                                    =
               Pr[R0|S1]Pr[S1] + Pr[R0|S0]Pr[S0] 𝑝𝑎 𝑝 + (1 − 𝑝𝑏 )(1 − 𝑝)

Figure I.1b illustrates the preceding equation. In the figure, the sample space is
represented by a unit square. Half of the square corresponds to S0 and half to
S1, so                     Similarly, half of the square corresponds to R0 and half
to R1, so                     Within the area representing S0, one quarter of that
area corresponds to R1, so                   Other conditional probabilities are
similarly evident.


                                 Page 1418 of 1641

### Visual source notes

The base-rate illustration uses event partitions and conditional probabilities to explain how diagnostic results change expected outcomes.

[Original PDF p. 1418 — asset-p1418-01 no Drive](https://drive.google.com/file/d/1zYWpkAf2qPwM3CIzkJ9fYM0uMAFBsM5P/view?usp=drivesdk) `Imagens/computer-security/asset-p1418-01.png` · [Original PDF p. 1418 — check-p1418 no Drive](https://drive.google.com/file/d/1zZ8X-tkRD_70c-tZaP142ZsGg9O98MvJ/view?usp=drivesdk) `Imagens/computer-security/check-p1418.png`

<!-- PDF_PAGE: 1419 -->

# PDF p. 1419

I.3 The Base Rate Fallacy
Demonstrated
Consider the following situation. A patient has a test for some disease that
comes back positive (indicating they have the disease). You are told the
following:



   •   The accuracy of the test is 87% (i.e., if a patient has the disease 87% of
       the time, the test yields the correct result, and if the patient does not have
       the disease 87% of the time, the test yields the correct result).
   •   The incidence of the disease in the population is 1%.

Given that the test is positive, how probable is it that the patient does not have
the disease? That is, what is the probability that this is a false alarm? We need
Bayes’ theorem to get the correct answer:

                                           Pr[positive/well]Pr[well]
Pr[well/positive] =
                          Pr[positive/disease]Pr[disease] + Pr[positive/well]Pr[well]
                                             (0.13)(0.99)
                     =                                            = 0.937
                                     (0.87)(0.01) + (0.13)(0.99)

Thus, in the vast majority of cases when a disease condition is detected, it is a
false alarm.

This problem, used in a study [PIAT91, PIAT94], was presented to a number
of people. Most subjects gave the answer 13%. The vast majority, including
many physicians, gave a number below 50%. Many physicians who guessed
wrong lamented, “If you are right, there is no point in making clinical tests!”
The reason most people get it wrong is that they do not take into account the
basic rate of incidence (the base rate) when intuitively solving the problem.
This error is known as the base rate fallacy [BARH80].

How could this problem be fixed? Suppose we could drive both of the correct
result rates to 99.9%. That is, suppose we have Pr[positive/disease] =
0.999 and Pr[negative/well] = 0.999. Plugging these numbers into the
                                  Page 1419 of 1641

[Original PDF p. 1419 — check-p1419 no Drive](https://drive.google.com/file/d/1YQYHZFMgPdV_vhu0M_sy91Py5ylo4pnT/view?usp=drivesdk) `Imagens/computer-security/check-p1419.png`

<!-- PDF_PAGE: 1420 -->

# PDF p. 1420

Equation (I.2), we get Pr[well/positive] = 0.09.Thus, if we can accurately
detect disease and accurately detect lack of disease at a level of 99.9%, then the
rate of false alarms will be 9%. This is much better, but still not ideal.
Moreover, again assume 99.9% accuracy, but now suppose the incidence of the
disease in the population is only 1/10000 = 0.0001. We then end up with a
rate of false alarms of 91%. In actual situations, [AXEL00] found that the
probabilities associated with IDSs were such that the false alarm rate was
unsatisfactory.




                                 Page 1420 of 1641

[Original PDF p. 1420 — check-p1420 no Drive](https://drive.google.com/file/d/13JgPxT5cHPGImIRP6xPC9okD-McPiMDA/view?usp=drivesdk) `Imagens/computer-security/check-p1420.png`

<!-- PDF_PAGE: 1421 -->

# PDF p. 1421

Page 1421 of 1641

[Original PDF p. 1421 — check-p1421 no Drive](https://drive.google.com/file/d/1tmMP5S5jnLa8BKoPT_ouPqOTYL9pXqpB/view?usp=drivesdk) `Imagens/computer-security/check-p1421.png`
