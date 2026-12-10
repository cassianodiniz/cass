# Front Matter

<!-- PDF_PAGE: 1 -->

# PDF p. 1

### Visual source notes

Original fifth-edition cover.

[Original PDF p. 1 — asset-p0001-01 no Drive](https://drive.google.com/file/d/1W9bgthvTT5nLMWwB-fozZkos9oWmMcJA/view?usp=drivesdk) `Imagens/computer-security/asset-p0001-01.png` · [Original PDF p. 1 — check-p0001 no Drive](https://drive.google.com/file/d/1CzDdOlmUymqO53r5LmNXbt3sfmaX-pz1/view?usp=drivesdk) `Imagens/computer-security/check-p0001.png`

<!-- PDF_PAGE: 2 -->

# PDF p. 2

## Computer Security Principles and Practice

Fifth Edition William Stallings

Lawrie Brown UNSW Canberra at the Australian Defence Force Academy

<!-- PDF_PAGE: 3 -->

# PDF p. 3

Content Management:

Tracy Johnson

Content Production:

Dr Rajul Jain

Product Management:

Tracy Johnson

Product Marketing:

Krista Clark and Wayne Stevens

Rights and Permissions:

Chandan Kumar

Please contact https://support.pearson.com/getsupport/s/ with any queries on this content.

Cover Image by ra2studio/123RF.

Microsoft and/or its respective suppliers make no representations about the suitability of the information contained in the documents and related graphics published as part of the services for any purpose. All such documents and related graphics are provided ' as is ' without warranty of any kind. Microsoft and/or its respective suppliers hereby disclaim all warranties and conditions with regard to this information, including all warranties and conditions of merchantability, whether express, implied or statutory, fitness for a particular purpose, title and non-infringement. In no event shall Microsoft and/or its respective suppliers be liable for any special, indirect or consequential damages or any damages whatsoever resulting from loss of use, data or profits, whether in an action of contract, negligence or other tortious action, arising out of or in connection with the use or performance of information available from the services.

The documents and related graphics contained herein could include technical inaccuracies or typographical errors.

<!-- PDF_PAGE: 4 -->

# PDF p. 4

Changes are periodically added to the information herein. Microsoft and/or its respective suppliers may make improvements and/or changes in the product(s) and/or the program(s) described herein at any time. Partial screen shots may be viewed in full within the software version specified.

Microsoft® and Windows® are registered trademarks of the Microsoft Corporation in the U.S.A. and other countries. This book is not sponsored or endorsed by or affiliated with the Microsoft Corporation.

Copyright © 2024, 2018, 2015 by Pearson Education, Inc. or its affiliates, 221 River Street, Hoboken, NJ 07030. All Rights Reserved. Manufactured in the United States of America. This publication is protected by copyright, and permission should be obtained from the publisher prior to any prohibited reproduction, storage in a retrieval system, or transmission in any form or by any means, electronic, mechanical, photocopying, recording, or otherwise. For information regarding permissions, request forms, and the appropriate contacts within the Pearson Education Global Rights and Permissions department, please visit www.pearsoned.com/permissions/.

Acknowledgments of third-party content appear on the appropriate page within the text.

PEARSON is an exclusive trademark owned by Pearson Education, Inc. or its affiliates in the U.S. and/or other countries.

<!-- PDF_PAGE: 5 -->

# PDF p. 5

Unless otherwise indicated herein, any third-party trademarks, logos, or icons that may appear in this work are the property of their respective owners, and any references to third-party trademarks, logos, icons, or other trade dress are for demonstrative or descriptive purposes only. Such references are not intended to imply any sponsorship, endorsement, authorization, or promotion of Pearson ' s products by the owners of such marks, or any relationship between the owner and Pearson Education, Inc., or its affiliates, authors, licensees, or distributors.

Library of Congress Cataloging-in-Publication Data

Names: Stallings, William, author. | Brown, Lawrie, author.

Title: Computer security : principles and practice / William Stallings, Lawrie Brown, UNSW Canberra at the Australian Defence Force Academy.

Description: Fifth edition. | Hoboken, NJ : Pearson Education, Inc., [2024] | Includes bibliographical references and index.

Identifiers: LCCN 2023000040 | ISBN 9780138091675 (hardcover) | ISBN 0138091676 (hardcover)

Subjects: LCSH: Computer security. | Computer networks -Security measures.

Classification: LCC QA76.9.A25 S685 2024 | DDC 005.8 -dc23/eng/20230109

<!-- PDF_PAGE: 6 -->

# PDF p. 6

LC record available at https://lccn.loc.gov/2023000040

                                              ISBN-10: 0-13-809167-6

                                       ISBN-13: 978-0-13-809167-5

Scout Automated Print Code




                             Page 6 of 1641

[Original PDF p. 6 — check-p0006 no Drive](https://drive.google.com/file/d/1ny6WM_aroItJpAZKD5CJQ0sEoY9aRfBs/view?usp=drivesdk) `Imagens/computer-security/check-p0006.png`

<!-- PDF_PAGE: 7 -->

# PDF p. 7

## For my loving wife, Tricia

To my extended family and friends, who helped make this all possible

-WS

-LB

<!-- PDF_PAGE: 8 -->

# PDF p. 8

Pearson’s Commitment to Diversity, Equity,
and Inclusion
Pearson is dedicated to creating bias-free content that reflects the diversity, depth, and
breadth of all learners’ lived experiences.

We embrace the many dimensions of diversity, including but not limited to race, ethnicity,
gender, sex, sexual orientation, socioeconomic status, ability, age, and religious or political
beliefs.

Education is a powerful force for equity and change in our world. It has the potential to
deliver opportunities that improve lives and enable economic mobility. As we work with
authors to create content for every product and service, we acknowledge our responsibility to
demonstrate inclusivity and incorporate diverse scholarship so that everyone can achieve
their potential through learning. As the world’s leading learning company, we have a duty to
help drive change and live up to our purpose to help more people create a better life for
themselves and to create a better world.

Our ambition is to purposefully contribute to a world where:

   •   Everyone has an equitable and lifelong opportunity to succeed through learning.
   •   Our educational content accurately reflects the histories and lived experiences of the
       learners we serve.
   •   Our educational products and services are inclusive and represent the rich diversity of
       learners.
   •   Our educational content prompts deeper discussions with students and motivates them
       to expand their own learning (and worldview).

Accessibility

We are also committed to providing products that are fully accessible to all learners. As per
Pearson’s guidelines for accessible educational Web media, we test and retest the capabilities
of our products against the highest standards for every release, following the WCAG
guidelines in developing new products for copyright year 2022 and beyond.

You can learn more about Pearson’s commitment to accessibility at
https://www.pearson.com/us/accessibility.html

Contact Us

While we work hard to present unbiased, fully accessible content, we want to hear from you
about any concerns or needs with this Pearson product so that we can investigate and address
them.

Please contact us with concerns about any potential bias at
https://www.pearson.com/report-bias.html




                                         Page 8 of 1641

[Original PDF p. 8 — check-p0008 no Drive](https://drive.google.com/file/d/1Rr4FIlmRMXUHyjsZ_fcq6wHTVWFrpC94/view?usp=drivesdk) `Imagens/computer-security/check-p0008.png`

<!-- PDF_PAGE: 9 -->

# PDF p. 9

For accessibility-related issues, such as using assistive technology with Pearson products,
alternative text requests, or accessibility documentation, email the Pearson Disability Support
team at disability.support@pearson.com




                                        Page 9 of 1641

[Original PDF p. 9 — check-p0009 no Drive](https://drive.google.com/file/d/1SaP3_GHL1bTqXJEgcaEX8evYKrkeGiKi/view?usp=drivesdk) `Imagens/computer-security/check-p0009.png`
