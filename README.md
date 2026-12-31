<!-- Little Tikes Story Dream Machine LTSDM custom cartridge SPI flash P25D80SH reverse engineering hex hexadecimal file format PCM audio extraction embedded Arduino a1800 codec general plus collection imhex hack .a18 .wav 16khz 16-bit signed mono -->


<h1 align="center">
  Custom Stories for the
  <br>
  Little Tikes Story Dream Machine (LTSDM)
</h1>

[![r/toddlers](https://img.shields.io/badge/r%2Ftoddlers-first_post-092328?logo=reddit)](https://www.reddit.com/r/toddlers/comments/1hm9kzs/hack_the_little_tikes_dream_machine/)
[![GainSec](https://img.shields.io/badge/GainSec-dreamprojector-12544F?logo=github)](https://github.com/GainSec/Little-Tikes-DreamProjector-Reverse-Engineering)
[![JK-dream](https://img.shields.io/badge/John--K-dreamsmith-2A835F?logo=github)](https://github.com/John-K/LittleTikesDreamProjector)
[![JK-codec](https://img.shields.io/badge/John--K-a1800--codec-2A835F?logo=github)](https://github.com/John-K/a1800_codec)
[![A1800-WebCoder](https://img.shields.io/badge/A1800-WebCoder-092328?logo=github)](https://mtkimmins.github.io/A1800-webcoder/)
[![LTSDM-FilmMaker](https://img.shields.io/badge/LTSDM-FilmMaker-092328?logo=github)](https://mtkimmins.github.io/LTSDM_filmmaker/)




![License](https://img.shields.io/badge/License-GPL--3.0-blue)
[![YT](https://img.shields.io/badge/YouTube-red?logo=youtube)](https://youtu.be/TxU2IYq_FqY)
[![wiki](https://img.shields.io/badge/Wiki-blue?logo=github)](https://github.com/mtkimmins/LTSDM_hack/wiki)
[![devlog](https://img.shields.io/badge/Devlog-yellow?logo=github)](https://github.com/mtkimmins/LTSDM_hack/wiki/Working-Developer-Log)

[![headline](./headline.svg)](https://github.com/mtkimmins/LTSDM_hack/wiki/19-September-2026)

🔜 [![byos](https://img.shields.io/badge/Build_My_Own_story-grey?style=for-the-badge)](https://github.com/mtkimmins/LTSDM-modder)
  
<h1 align="center">What Is This?</h1>
<img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT6T85_2Bq7C5ENhbM_02QsqHP0uwPh_4JUz7wYPDEt2z_kRJ-Nr4eMbuc-&s=10" alt="Little Tikes Story Dream Machine Projector & Cartridges"> <i>not my image</i><br><br><br>


<body>
  The <a href="https://www.littletikes.com/collections/story-dream-machine?srsltid=AU7gw4WqiQ8R5CqPzf9FcHDLHLqfhu1rZ22Jz5EO_xHfze3l0G6kVn3B">Little Tikes Story Dream Machine (LTSDM)</a> is a toy projector geared towards young children. Each story is kept in a cartridge, or "book," that is physically inserted into the projector. Inside, the cartridge holds the following:
  
  1) audio data to be played on the projector's speakers
  2) digital instructions for the projector's rear light display
  3) twelve film slides depicting the pages of the book which the projector shines out

  Despite the appeal, the LTSDM has a few notable drawbacks:
  * Stories are highly condensed narrations spanning only about 2-3 minutes per cartridge
  * Little Tikes currently offers stories in a limited number of languages, namely: English, French, and Spanish
  * Younger children may find that the official cartridges are difficult to remove from the projector without adult assistance despite the ejection button
  * Although Little Tikes offers quite a decent collection of stories, they must be purchased in fixed bundles. This restricts the amount of freedom consumers have over story collection
  * Triple-set bundles cost roughly $24 CAD per set. This works out to about $8 per cartridge. I wonder if these could be modded for cheaper
  * Custom stories personalized to one's own children are not officially supported

  These drawbacks have led to many parents abandoning or returning the LTSDM for other audiovisual products, like [Yoto](https://ca.yotoplay.com/).

  Despite these valid criticisms, I retain a vision of making personalized stories for my own children using the methods provided by the LTSDM. As a byproduct of my effort, I believe that any success from this effort is to be shared, and that others may benefit in the same way easier than starting from scratch.

  I aim to allow any parent, caregiver, or individual to design and build their own custom cartridges compatible with the LTSDM, permitting personalized audiovisual media to be depicted by their projector.
</body>
<img src="https://github.com/mtkimmins/LTSDM_hack/blob/main/devlog/images/shield/final/final.jpg">
<i>The final arduino shield I made to flash custom data onto existing cartridges</i><br><br><br>


<h1 align="center">Where Are We At?</h1>

The project consists of reverse engineering all aspects of an LTSDM cartridge to allow for fully customizable narratives. These aspects are divided into **Data**, **Case**, **Circuitry**, and **Film**.

![data](https://img.shields.io/badge/Data-Light_table_investigation-092328)  
[![case](https://img.shields.io/badge/Case-Onshape_document_started-12544F)](https://cad.onshape.com/documents/4850f84e2c0b7173a3334833/w/9fd88bd07d60816dd0879c62/e/c7c9a6f55260195c4d7220c2?renderMode=0&uiState=6b365262050032ca08643ca4)  
![circuitry](https://img.shields.io/badge/Circuitry-Finished_PCB_and_parts_shipping_back-2A835F)  
![film](https://img.shields.io/badge/Film-Test_2_printed_with_actual_photos-8BBB92)  


  ## ⚠️ DISCLAIMER ⚠️ 
  This repository is for <b>educational use only</b>. The scripts and tools provided here are intended to support legal reverse engineering and modding of content already owned by the user. Please do not use this information to distribute unauthorized copyright products.
</div>
