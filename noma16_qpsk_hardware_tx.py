#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: noma16_qpsk_hardware_tx
# GNU Radio version: 3.9.0.0

from distutils.version import StrictVersion

if __name__ == '__main__':
    import ctypes
    import sys
    if sys.platform.startswith('linux'):
        try:
            x11 = ctypes.cdll.LoadLibrary('libX11.so')
            x11.XInitThreads()
        except:
            print("Warning: failed to XInitThreads()")

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio.filter import firdes
import sip
from gnuradio import analog
from gnuradio import blocks
import numpy
from gnuradio import digital
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import uhd
import time
from gnuradio.filter import pfb
from gnuradio.qtgui import Range, RangeWidget
from PyQt5 import QtCore
import numpy as np



from gnuradio import qtgui

class noma16_qpsk_hardware_tx(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "noma16_qpsk_hardware_tx", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("noma16_qpsk_hardware_tx")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except:
            pass
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "noma16_qpsk_hardware_tx")

        try:
            if StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
                self.restoreGeometry(self.settings.value("geometry").toByteArray())
            else:
                self.restoreGeometry(self.settings.value("geometry"))
        except:
            pass

        ##################################################
        # Variables
        ##################################################
        self.p2 = p2 = 0.2
        self.sp2 = sp2 = np.sqrt(p2)
        self.d2 = d2 = sp2*1/np.sqrt(2)
        self.d = d = 1/np.sqrt(2)
        self.snr = snr = 40
        self.ptx = ptx = 1
        self.const2 = const2 = digital.constellation_calcdist([(d2 + d2*1j ), (-d2 + d2*1j), (-d2 - d2*1j), (+d2 - d2*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.const1 = const1 = digital.constellation_calcdist([(d + d*1j ), (-d + d*1j), (-d - d*1j), (+d - d*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.sps = sps = 2
        self.sigma2 = sigma2 = ptx / (10 ** (snr / 10))
        self.points_const = points_const = np.array([i + j for i in const1.points() for j in const2.points()])
        self.p1 = p1 = 1
        self.nfilts = nfilts = 32
        self.excess_bw = excess_bw = 0.3
        self.sp1 = sp1 = np.sqrt(p1)
        self.sigma = sigma = np.sqrt(sigma2)
        self.samp_rate = samp_rate = 5e6
        self.rrc_taps_tx = rrc_taps_tx = firdes.root_raised_cosine(nfilts, nfilts, 1.0, excess_bw, 11*sps*nfilts)
        self.pavg = pavg = np.sum(np.abs(points_const)**2)/len(points_const)
        self.noise_volt = noise_volt = 0
        self.mod_avg = mod_avg = np.sum(np.abs(points_const))/len(points_const)
        self.gain_tx = gain_tx = 10
        self.gain_rx = gain_rx = 20
        self.freq = freq = 900e6
        self.dispersion = dispersion = 0.0022
        self.const_qpsk = const_qpsk = digital.constellation_calcdist([(d + d*1j ), (-d + d*1j), (-d - d*1j), (+d - d*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.const = const = digital.constellation_calcdist(points_const, [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.a = a = 1
        self.Lp = Lp = 200

        ##################################################
        # Blocks
        ##################################################
        self.controls = Qt.QTabWidget()
        self.controls_widget_0 = Qt.QWidget()
        self.controls_layout_0 = Qt.QBoxLayout(Qt.QBoxLayout.TopToBottom, self.controls_widget_0)
        self.controls_grid_layout_0 = Qt.QGridLayout()
        self.controls_layout_0.addLayout(self.controls_grid_layout_0)
        self.controls.addTab(self.controls_widget_0, 'TX')
        self.controls_widget_1 = Qt.QWidget()
        self.controls_layout_1 = Qt.QBoxLayout(Qt.QBoxLayout.TopToBottom, self.controls_widget_1)
        self.controls_grid_layout_1 = Qt.QGridLayout()
        self.controls_layout_1.addLayout(self.controls_grid_layout_1)
        self.controls.addTab(self.controls_widget_1, 'RX')
        self.top_grid_layout.addWidget(self.controls, 0, 0, 1, 2)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._gain_tx_range = Range(0, 40, 1, 10, 200)
        self._gain_tx_win = RangeWidget(self._gain_tx_range, self.set_gain_tx, 'gain_tx', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_tx_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._snr_range = Range(0, 200, 0.1, 40, 200)
        self._snr_win = RangeWidget(self._snr_range, self.set_snr, 'SNR', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._snr_win, 2, 1, 1, 1)
        for r in range(2, 3):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self.qtgui_sink_x_1 = qtgui.sink_c(
            1024, #fftsize
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "Tx_Signal", #name
            True, #plotfreq
            True, #plotwaterfall
            True, #plottime
            True, #plotconst
            None # parent
        )
        self.qtgui_sink_x_1.set_update_time(1.0/10)
        self._qtgui_sink_x_1_win = sip.wrapinstance(self.qtgui_sink_x_1.pyqwidget(), Qt.QWidget)

        self.qtgui_sink_x_1.enable_rf_freq(False)

        self.top_grid_layout.addWidget(self._qtgui_sink_x_1_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_const_sink_x_1 = qtgui.const_sink_c(
            1024, #size
            "Tx_Constellation", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_1.set_update_time(0.10)
        self.qtgui_const_sink_x_1.set_y_axis(-2, 2)
        self.qtgui_const_sink_x_1.set_x_axis(-2, 2)
        self.qtgui_const_sink_x_1.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_1.enable_autoscale(False)
        self.qtgui_const_sink_x_1.enable_grid(True)
        self.qtgui_const_sink_x_1.enable_axis_labels(True)


        labels = ['', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "red", "red", "red",
            "red", "red", "red", "red", "red"]
        styles = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        markers = [0, 0, 0, 0, 0,
            0, 0, 0, 0, 0]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_const_sink_x_1.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_1.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_1.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_1.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_1.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_1.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_1.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_1_win = sip.wrapinstance(self.qtgui_const_sink_x_1.pyqwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_const_sink_x_1_win, 2, 0, 1, 1)
        for r in range(2, 3):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._noise_volt_range = Range(0, 2, 0.01, 0, 200)
        self._noise_volt_win = RangeWidget(self._noise_volt_range, self.set_noise_volt, 'Noise Voltage', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._noise_volt_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._gain_rx_range = Range(0, 70, 1, 20, 200)
        self._gain_rx_win = RangeWidget(self._gain_rx_range, self.set_gain_rx, 'gain_rx', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_rx_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._a_range = Range(0, 2, 0.001, 1, 200)
        self._a_win = RangeWidget(self._a_range, self.set_a, 'a', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._a_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self.uhd_usrp_sink_0_0 = uhd.usrp_sink(
            ",".join(("addr0=192.168.1.150", "")),
            uhd.stream_args(
                cpu_format="fc32",
                args='',
                channels=list(range(0,1)),
            ),
            '',
        )
        self.uhd_usrp_sink_0_0.set_samp_rate(samp_rate)
        # No synchronization enforced.

        self.uhd_usrp_sink_0_0.set_center_freq(2.45e9, 0)
        self.uhd_usrp_sink_0_0.set_antenna("TX/RX", 0)
        self.uhd_usrp_sink_0_0.set_gain(gain_tx, 0)
        self.qtgui_number_sink_0_0 = qtgui.number_sink(
            gr.sizeof_float,
            0,
            qtgui.NUM_GRAPH_HORIZ,
            1,
            None # parent
        )
        self.qtgui_number_sink_0_0.set_update_time(0.10)
        self.qtgui_number_sink_0_0.set_title("Out Tx")

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        units = ['', '', '', '', '',
            '', '', '', '', '']
        colors = [("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"),
            ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black")]
        factor = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]

        for i in range(1):
            self.qtgui_number_sink_0_0.set_min(i, -1)
            self.qtgui_number_sink_0_0.set_max(i, 1)
            self.qtgui_number_sink_0_0.set_color(i, colors[i][0], colors[i][1])
            if len(labels[i]) == 0:
                self.qtgui_number_sink_0_0.set_label(i, "Data {0}".format(i))
            else:
                self.qtgui_number_sink_0_0.set_label(i, labels[i])
            self.qtgui_number_sink_0_0.set_unit(i, units[i])
            self.qtgui_number_sink_0_0.set_factor(i, factor[i])

        self.qtgui_number_sink_0_0.enable_autoscale(False)
        self._qtgui_number_sink_0_0_win = sip.wrapinstance(self.qtgui_number_sink_0_0.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_number_sink_0_0_win)
        self.pfb_arb_resampler_xxx_0 = pfb.arb_resampler_ccf(
            sps,
            taps=rrc_taps_tx,
            flt_size=nfilts)
        self.pfb_arb_resampler_xxx_0.declare_sample_delay(0)
        self.digital_diff_encoder_bb_0_0 = digital.diff_encoder_bb(4)
        self.digital_diff_encoder_bb_0 = digital.diff_encoder_bb(4)
        self.digital_crc32_bb_0_0 = digital.crc32_bb(False, "packet_len", True)
        self.digital_crc32_bb_0 = digital.crc32_bb(False, "packet_len", True)
        self.digital_chunks_to_symbols_xx_0_0 = digital.chunks_to_symbols_bc(const2.points(), 1)
        self.digital_chunks_to_symbols_xx_0 = digital.chunks_to_symbols_bc(const1.points(), 1)
        self.blocks_vector_source_x_1_0 = blocks.vector_source_b([24, 226, 158, 69,0,Lp+4,0,Lp+4], True, 1, [])
        self.blocks_vector_source_x_1 = blocks.vector_source_b([225,90,232,147,0,Lp+4,0,Lp+4], True, 1, [])
        self.blocks_stream_to_tagged_stream_0_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, Lp, "packet_len")
        self.blocks_stream_to_tagged_stream_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, Lp, "packet_len")
        self.blocks_stream_mux_0_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_stream_mux_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_packed_to_unpacked_xx_0_0 = blocks.packed_to_unpacked_bb(2, gr.GR_MSB_FIRST)
        self.blocks_packed_to_unpacked_xx_0 = blocks.packed_to_unpacked_bb(2, gr.GR_MSB_FIRST)
        self.blocks_multiply_const_vxx_1 = blocks.multiply_const_cc(1)
        self.blocks_multiply_const_vxx_0_0 = blocks.multiply_const_cc(0.1)
        self.blocks_multiply_const_vxx_0 = blocks.multiply_const_cc(1/np.sqrt(1+p2))
        self.blocks_moving_average_xx_0_0 = blocks.moving_average_ff(100000, 0.00001, 4000, 1)
        self.blocks_complex_to_mag_squared_0_0 = blocks.complex_to_mag_squared(1)
        self.blocks_add_xx_0_0 = blocks.add_vcc(1)
        self.blocks_add_xx_0 = blocks.add_vcc(1)
        self.analog_random_source_x_0_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 256, 10000000))), True)
        self.analog_random_source_x_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 256, 10000000))), True)
        self.analog_noise_source_x_0 = analog.noise_source_c(analog.GR_GAUSSIAN, sigma*np.sqrt(sps), 0)



        ##################################################
        # Connections
        ##################################################
        self.connect((self.analog_noise_source_x_0, 0), (self.blocks_multiply_const_vxx_1, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.blocks_stream_to_tagged_stream_0, 0))
        self.connect((self.analog_random_source_x_0_0, 0), (self.blocks_stream_to_tagged_stream_0_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.blocks_complex_to_mag_squared_0_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.pfb_arb_resampler_xxx_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.qtgui_const_sink_x_1, 0))
        self.connect((self.blocks_add_xx_0_0, 0), (self.blocks_multiply_const_vxx_0_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_0, 0), (self.blocks_moving_average_xx_0_0, 0))
        self.connect((self.blocks_moving_average_xx_0_0, 0), (self.qtgui_number_sink_0_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0, 0), (self.uhd_usrp_sink_0_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0_0, 0), (self.blocks_multiply_const_vxx_0, 0))
        self.connect((self.blocks_multiply_const_vxx_1, 0), (self.blocks_add_xx_0_0, 0))
        self.connect((self.blocks_packed_to_unpacked_xx_0, 0), (self.digital_diff_encoder_bb_0, 0))
        self.connect((self.blocks_packed_to_unpacked_xx_0_0, 0), (self.digital_diff_encoder_bb_0_0, 0))
        self.connect((self.blocks_stream_mux_0, 0), (self.blocks_packed_to_unpacked_xx_0, 0))
        self.connect((self.blocks_stream_mux_0_0, 0), (self.blocks_packed_to_unpacked_xx_0_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0, 0), (self.digital_crc32_bb_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0_0, 0), (self.digital_crc32_bb_0_0, 0))
        self.connect((self.blocks_vector_source_x_1, 0), (self.blocks_stream_mux_0, 0))
        self.connect((self.blocks_vector_source_x_1_0, 0), (self.blocks_stream_mux_0_0, 0))
        self.connect((self.digital_chunks_to_symbols_xx_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.digital_chunks_to_symbols_xx_0_0, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.digital_crc32_bb_0, 0), (self.blocks_stream_mux_0, 1))
        self.connect((self.digital_crc32_bb_0_0, 0), (self.blocks_stream_mux_0_0, 1))
        self.connect((self.digital_diff_encoder_bb_0, 0), (self.digital_chunks_to_symbols_xx_0, 0))
        self.connect((self.digital_diff_encoder_bb_0_0, 0), (self.digital_chunks_to_symbols_xx_0_0, 0))
        self.connect((self.pfb_arb_resampler_xxx_0, 0), (self.blocks_add_xx_0_0, 1))
        self.connect((self.pfb_arb_resampler_xxx_0, 0), (self.qtgui_sink_x_1, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "noma16_qpsk_hardware_tx")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_p2(self):
        return self.p2

    def set_p2(self, p2):
        self.p2 = p2
        self.set_sp2(np.sqrt(self.p2))
        self.blocks_multiply_const_vxx_0.set_k(1/np.sqrt(1+self.p2))

    def get_sp2(self):
        return self.sp2

    def set_sp2(self, sp2):
        self.sp2 = sp2
        self.set_d2(self.sp2*1/np.sqrt(2))

    def get_d2(self):
        return self.d2

    def set_d2(self, d2):
        self.d2 = d2

    def get_d(self):
        return self.d

    def set_d(self, d):
        self.d = d

    def get_snr(self):
        return self.snr

    def set_snr(self, snr):
        self.snr = snr
        self.set_sigma2(self.ptx / (10 ** (self.snr / 10)))

    def get_ptx(self):
        return self.ptx

    def set_ptx(self, ptx):
        self.ptx = ptx
        self.set_sigma2(self.ptx / (10 ** (self.snr / 10)))

    def get_const2(self):
        return self.const2

    def set_const2(self, const2):
        self.const2 = const2

    def get_const1(self):
        return self.const1

    def set_const1(self, const1):
        self.const1 = const1

    def get_sps(self):
        return self.sps

    def set_sps(self, sps):
        self.sps = sps
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))
        self.analog_noise_source_x_0.set_amplitude(self.sigma*np.sqrt(self.sps))
        self.pfb_arb_resampler_xxx_0.set_rate(self.sps)

    def get_sigma2(self):
        return self.sigma2

    def set_sigma2(self, sigma2):
        self.sigma2 = sigma2
        self.set_sigma(np.sqrt(self.sigma2))

    def get_points_const(self):
        return self.points_const

    def set_points_const(self, points_const):
        self.points_const = points_const
        self.set_mod_avg(np.sum(np.abs(self.points_const))/len(self.points_const))
        self.set_pavg(np.sum(np.abs(self.points_const)**2)/len(self.points_const))

    def get_p1(self):
        return self.p1

    def set_p1(self, p1):
        self.p1 = p1
        self.set_sp1(np.sqrt(self.p1))

    def get_nfilts(self):
        return self.nfilts

    def set_nfilts(self, nfilts):
        self.nfilts = nfilts
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))

    def get_excess_bw(self):
        return self.excess_bw

    def set_excess_bw(self, excess_bw):
        self.excess_bw = excess_bw
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))

    def get_sp1(self):
        return self.sp1

    def set_sp1(self, sp1):
        self.sp1 = sp1

    def get_sigma(self):
        return self.sigma

    def set_sigma(self, sigma):
        self.sigma = sigma
        self.analog_noise_source_x_0.set_amplitude(self.sigma*np.sqrt(self.sps))

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.qtgui_sink_x_1.set_frequency_range(0, self.samp_rate)
        self.uhd_usrp_sink_0_0.set_samp_rate(self.samp_rate)

    def get_rrc_taps_tx(self):
        return self.rrc_taps_tx

    def set_rrc_taps_tx(self, rrc_taps_tx):
        self.rrc_taps_tx = rrc_taps_tx
        self.pfb_arb_resampler_xxx_0.set_taps(self.rrc_taps_tx)

    def get_pavg(self):
        return self.pavg

    def set_pavg(self, pavg):
        self.pavg = pavg

    def get_noise_volt(self):
        return self.noise_volt

    def set_noise_volt(self, noise_volt):
        self.noise_volt = noise_volt

    def get_mod_avg(self):
        return self.mod_avg

    def set_mod_avg(self, mod_avg):
        self.mod_avg = mod_avg

    def get_gain_tx(self):
        return self.gain_tx

    def set_gain_tx(self, gain_tx):
        self.gain_tx = gain_tx
        self.uhd_usrp_sink_0_0.set_gain(self.gain_tx, 0)

    def get_gain_rx(self):
        return self.gain_rx

    def set_gain_rx(self, gain_rx):
        self.gain_rx = gain_rx

    def get_freq(self):
        return self.freq

    def set_freq(self, freq):
        self.freq = freq

    def get_dispersion(self):
        return self.dispersion

    def set_dispersion(self, dispersion):
        self.dispersion = dispersion

    def get_const_qpsk(self):
        return self.const_qpsk

    def set_const_qpsk(self, const_qpsk):
        self.const_qpsk = const_qpsk

    def get_const(self):
        return self.const

    def set_const(self, const):
        self.const = const

    def get_a(self):
        return self.a

    def set_a(self, a):
        self.a = a

    def get_Lp(self):
        return self.Lp

    def set_Lp(self, Lp):
        self.Lp = Lp
        self.blocks_stream_to_tagged_stream_0.set_packet_len(self.Lp)
        self.blocks_stream_to_tagged_stream_0.set_packet_len_pmt(self.Lp)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len(self.Lp)
        self.blocks_stream_to_tagged_stream_0_0.set_packet_len_pmt(self.Lp)
        self.blocks_vector_source_x_1.set_data([225,90,232,147,0,self.Lp+4,0,self.Lp+4], [])
        self.blocks_vector_source_x_1_0.set_data([24, 226, 158, 69,0,self.Lp+4,0,self.Lp+4], [])




def main(top_block_cls=noma16_qpsk_hardware_tx, options=None):

    if StrictVersion("4.5.0") <= StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
        style = gr.prefs().get_string('qtgui', 'style', 'raster')
        Qt.QApplication.setGraphicsSystem(style)
    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
