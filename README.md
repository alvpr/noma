# A Practical Implementation of mmWave NOMA With IRS-Aided Indoor Coverage Extension
 
## Please cite this paper

This repository contains the software-defined radio (SDR) prototype implementation code for the paper: Á. Pendás-Recondo et al., "A Practical Implementation of mmWave NOMA With IRS-Aided Indoor Coverage Extension," in IEEE Transactions on Communications, vol. 73, no. 12, pp. 13741-13757, Dec. 2025, doi: 10.1109/TCOMM.2025.3610214.

The paper is open access and available here: [https://ieeexplore.ieee.org/document/11816459](https://ieeexplore.ieee.org/document/11164816)

> Á. Pendás-Recondo et al., "A Practical Implementation of mmWave NOMA With IRS-Aided Indoor Coverage Extension," in *IEEE Transactions on Communications*, vol. 73, no. 12, pp. 13741-13757, Dec. 2025, doi: DOI [10.1109/TCOMM.2025.3610214](https://doi.org/10.1109/TCOMM.2025.3610214).
> 
Part of this work was presented at IEEE 2025 19th European Conference on Antennas and Propagation (EuCAP), Stockholm, Sweden, 30 March 2025 - 04 April 2025.

![GNU Radio flowgraph for the two-user NOMA receiver](image.png)


## Getting Started
You will find the GNU Radio companion flowgraphs (.grc) and Python files for constellation strategies (a)-(d) (see Table II in the paper). Legend: rot for (b); qam_pam for (c); pam for (d); nomaM denotes M points for the superposed constellation; _coded denotes additional channel coding (not considered in the paper, here just for testing purposes). For instructions on installing GNU Radio check [here](https://wiki.gnuradio.org/index.php/InstallingGR) . To run the flowgraphs you will need to install the out-of-tree module gr-demostrador (for instructions, check [here](https://wiki.gnuradio.org/index.php/OutOfTreeModules)).
Mind that the GNU Radio version is 3.9. Nevertheless, the only blocks needed are demonstrator_crc32_check and disp_meas, and constellation_joint_decoder, which may be installed manually in a different version. The functions of those blocks are (see the paper):
- **Dispersion Meas** -> Estimate EVM.
- **Constellation Joint Decoder** -> JMLD for the superposed constellation of both private streams.
- **CRC32 Check** -> Check CRC32 field of a given number of packets and estimate SER.

You will also have to change the ursp address in the blocks UHD:USRP Source and UHD:USRP Sink to match the address of your hardware.



## Implementation Videos

- [Watch Video IRS Coverage](https://alvpr.github.io/noma/Video1.mp4)
- [Watch Video Coverage without IRS](https://alvpr.github.io/noma/Video2.mp4)
