#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: noma16_rot_hardware_coded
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
from gnuradio import filter
from gnuradio import fec
from gnuradio import gr
from gnuradio.fft import window
import sys
import signal
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import uhd
import time
from gnuradio.fec import polar
from gnuradio.filter import pfb
from gnuradio.qtgui import Range, RangeWidget
from PyQt5 import QtCore
import demonstrator
import numpy as np



from gnuradio import qtgui

class noma16_rot_hardware_coded(gr.top_block, Qt.QWidget):

    def __init__(self, frame_size=120, puncpat='11'):
        gr.top_block.__init__(self, "noma16_rot_hardware_coded", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("noma16_rot_hardware_coded")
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

        self.settings = Qt.QSettings("GNU Radio", "noma16_rot_hardware_coded")

        try:
            if StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
                self.restoreGeometry(self.settings.value("geometry").toByteArray())
            else:
                self.restoreGeometry(self.settings.value("geometry"))
        except:
            pass

        ##################################################
        # Parameters
        ##################################################
        self.frame_size = frame_size
        self.puncpat = puncpat

        ##################################################
        # Variables
        ##################################################
        self.p2 = p2 = 0.2
        self.sp2 = sp2 = np.sqrt(p2)
        self.d2 = d2 =  sp2*1/np.sqrt(2)
        self.d = d = 1/np.sqrt(2)
        self.const_base = const_base = digital.qam_constellation(16,True,digital.mod_codes.GRAY_CODE,False)
        self.block_size = block_size = 2048
        self.snr = snr = 200
        self.ptx = ptx = 1
        self.polar_config = polar_config = polar.load_frozen_bits_info(False, polar.CHANNEL_TYPE_BEC, block_size, frame_size * 8, 0, 32)
        self.p16 = p16 = const_base.points()
        self.const2 = const2 = digital.constellation_calcdist([(d2 + d2*1j ), (-d2 + d2*1j), (-d2 - d2*1j), (+d2 - d2*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.const1 = const1 = digital.constellation_calcdist([(d + d*1j ), (-d + d*1j), (-d - d*1j), (+d - d*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.sps = sps = 2
        self.sigma2 = sigma2 = ptx / (10 ** (snr / 10))
        self.rot02 = rot02 = 0.2248
        self.polar_decoder_sc = polar_decoder_sc = fec.polar_decoder_sc.make(block_size,frame_size * 8, polar_config['positions'], polar_config['values'])
        self.points_const = points_const = np.array([i + j for i in const1.points() for j in const2.points()])
        self.pavg16 = pavg16 = np.sum(np.abs(p16)**2)/len(p16)
        self.p1 = p1 = 1
        self.nfilts = nfilts = 32
        self.n_info_bits = n_info_bits = frame_size * 8
        self.excess_bw = excess_bw = 0.35
        self.timing_loop_bw = timing_loop_bw = 6.28/200
        self.sp1 = sp1 = np.sqrt(p1)
        self.sigma = sigma = np.sqrt(sigma2)
        self.samp_rate = samp_rate = 5e6
        self.rrc_taps_tx = rrc_taps_tx = firdes.root_raised_cosine(nfilts, nfilts, 1.0, excess_bw, 11*sps*nfilts)
        self.rrc_taps = rrc_taps = firdes.root_raised_cosine(nfilts, nfilts, 1.0/float(sps), excess_bw, 11*sps*nfilts)
        self.rot2 = rot2 = np.exp(rot02 * 1j)
        self.rot1 = rot1 = 0.5236
        self.rot04 = rot04 = 0.3208
        self.rot01 = rot01 = 0.1588
        self.polar_encoder_tagged_2 = polar_encoder_tagged_2 = fec.polar_encoder.make(block_size,n_info_bits, polar_config['positions'], polar_config['values'], False)
        self.polar_encoder_tagged = polar_encoder_tagged = fec.polar_encoder.make(block_size,n_info_bits, polar_config['positions'], polar_config['values'], False)
        self.polar_decoder_sc_2 = polar_decoder_sc_2 = fec.polar_decoder_sc.make(block_size,frame_size * 8, polar_config['positions'], polar_config['values'])
        self.phase_bw = phase_bw = 6.28/200
        self.pconst16 = pconst16 = p16/np.sqrt(pavg16)
        self.pavg = pavg = np.sum(np.abs(points_const)**2)/len(points_const)
        self.noise_volt = noise_volt = 0
        self.mod_avg = mod_avg = np.sum(np.abs(points_const))/len(points_const)
        self.gain_tx = gain_tx = 5
        self.gain_rx = gain_rx = 20
        self.freq = freq = 900e6
        self.eq_gain = eq_gain = 0.0001
        self.dispersion = dispersion = 0.0022
        self.const_qpsk = const_qpsk = digital.constellation_calcdist([(d + d*1j ), (-d + d*1j), (-d - d*1j), (+d - d*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.const1_qpsk = const1_qpsk = digital.constellation_calcdist([(d + d*1j ), (-d + d*1j), (-d - d*1j), (+d - d*1j)], [0,1,2,3],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.const = const = digital.constellation_calcdist(points_const, [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
        1, 1, digital.constellation.NO_NORMALIZATION).base()
        self.arity = arity = 4
        self.a = a = 1
        self.Lp = Lp = 252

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
        self._phase_bw_range = Range(0.0, 0.1, 0.01, 6.28/200, 200)
        self._phase_bw_win = RangeWidget(self._phase_bw_range, self.set_phase_bw, 'Phase: Bandwidth', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._phase_bw_win, 1, 1, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self._gain_tx_range = Range(0, 30, 1, 5, 200)
        self._gain_tx_win = RangeWidget(self._gain_tx_range, self.set_gain_tx, 'gain_tx', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._gain_tx_win, 0, 0, 1, 1)
        for r in range(0, 1):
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
        self._timing_loop_bw_range = Range(0.0, 0.1, 0.001, 6.28/200, 200)
        self._timing_loop_bw_win = RangeWidget(self._timing_loop_bw_range, self.set_timing_loop_bw, 'timing_loop_bw', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._timing_loop_bw_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self._snr_range = Range(0, 200, 0.1, 200, 200)
        self._snr_win = RangeWidget(self._snr_range, self.set_snr, 'SNR', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._snr_win, 2, 1, 1, 1)
        for r in range(2, 3):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(1, 2):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self.qtgui_sink_x_1_0 = qtgui.sink_c(
            1024, #fftsize
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            samp_rate, #bw
            "Rx_Signal", #name
            True, #plotfreq
            True, #plotwaterfall
            True, #plottime
            True, #plotconst
            None # parent
        )
        self.qtgui_sink_x_1_0.set_update_time(1.0/10)
        self._qtgui_sink_x_1_0_win = sip.wrapinstance(self.qtgui_sink_x_1_0.pyqwidget(), Qt.QWidget)

        self.qtgui_sink_x_1_0.enable_rf_freq(False)

        self.top_grid_layout.addWidget(self._qtgui_sink_x_1_0_win, 1, 1, 1, 1)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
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
        self.qtgui_const_sink_x_0 = qtgui.const_sink_c(
            1024, #size
            "RX_Constellation", #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_const_sink_x_0.set_update_time(0.10)
        self.qtgui_const_sink_x_0.set_y_axis(-2, 2)
        self.qtgui_const_sink_x_0.set_x_axis(-2, 2)
        self.qtgui_const_sink_x_0.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, "")
        self.qtgui_const_sink_x_0.enable_autoscale(False)
        self.qtgui_const_sink_x_0.enable_grid(True)
        self.qtgui_const_sink_x_0.enable_axis_labels(True)


        labels = ['Rx_Constellation', '', '', '', '',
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
                self.qtgui_const_sink_x_0.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_const_sink_x_0.set_line_label(i, labels[i])
            self.qtgui_const_sink_x_0.set_line_width(i, widths[i])
            self.qtgui_const_sink_x_0.set_line_color(i, colors[i])
            self.qtgui_const_sink_x_0.set_line_style(i, styles[i])
            self.qtgui_const_sink_x_0.set_line_marker(i, markers[i])
            self.qtgui_const_sink_x_0.set_line_alpha(i, alphas[i])

        self._qtgui_const_sink_x_0_win = sip.wrapinstance(self.qtgui_const_sink_x_0.pyqwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_const_sink_x_0_win, 2, 1, 1, 1)
        for r in range(2, 3):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self._noise_volt_range = Range(0, 2, 0.01, 0, 200)
        self._noise_volt_win = RangeWidget(self._noise_volt_range, self.set_noise_volt, 'Noise Voltage', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_0.addWidget(self._noise_volt_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_0.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_0.setColumnStretch(c, 1)
        self._eq_gain_range = Range(0.0, 0.001, 0.0001, 0.0001, 200)
        self._eq_gain_win = RangeWidget(self._eq_gain_range, self.set_eq_gain, 'Equalizer: rate', "counter_slider", float, QtCore.Qt.Horizontal)
        self.controls_grid_layout_1.addWidget(self._eq_gain_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.controls_grid_layout_1.setRowStretch(r, 1)
        for c in range(0, 1):
            self.controls_grid_layout_1.setColumnStretch(c, 1)
        self.uhd_usrp_source_0_0 = uhd.usrp_source(
            ",".join(("addr0=192.168.1.151", "")),
            uhd.stream_args(
                cpu_format="fc32",
                args='',
                channels=list(range(0,1)),
            ),
        )
        self.uhd_usrp_source_0_0.set_samp_rate(samp_rate)
        # No synchronization enforced.

        self.uhd_usrp_source_0_0.set_center_freq(4.45e9, 0)
        self.uhd_usrp_source_0_0.set_antenna("TX/RX", 0)
        self.uhd_usrp_source_0_0.set_bandwidth(10e6, 0)
        self.uhd_usrp_source_0_0.set_rx_agc(False, 0)
        self.uhd_usrp_source_0_0.set_gain(gain_rx, 0)
        self.uhd_usrp_source_0_0.set_auto_dc_offset(True, 0)
        self.uhd_usrp_source_0_0.set_auto_iq_balance(True, 0)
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
        self.qtgui_number_sink_0 = qtgui.number_sink(
            gr.sizeof_float,
            0,
            qtgui.NUM_GRAPH_HORIZ,
            1,
            None # parent
        )
        self.qtgui_number_sink_0.set_update_time(0.10)
        self.qtgui_number_sink_0.set_title("Out AGC")

        labels = ['', '', '', '', '',
            '', '', '', '', '']
        units = ['', '', '', '', '',
            '', '', '', '', '']
        colors = [("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"),
            ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black"), ("black", "black")]
        factor = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]

        for i in range(1):
            self.qtgui_number_sink_0.set_min(i, -1)
            self.qtgui_number_sink_0.set_max(i, 1)
            self.qtgui_number_sink_0.set_color(i, colors[i][0], colors[i][1])
            if len(labels[i]) == 0:
                self.qtgui_number_sink_0.set_label(i, "Data {0}".format(i))
            else:
                self.qtgui_number_sink_0.set_label(i, labels[i])
            self.qtgui_number_sink_0.set_unit(i, units[i])
            self.qtgui_number_sink_0.set_factor(i, factor[i])

        self.qtgui_number_sink_0.enable_autoscale(False)
        self._qtgui_number_sink_0_win = sip.wrapinstance(self.qtgui_number_sink_0.pyqwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_number_sink_0_win)
        self.pfb_arb_resampler_xxx_0 = pfb.arb_resampler_ccf(
            sps,
            taps=rrc_taps_tx,
            flt_size=nfilts)
        self.pfb_arb_resampler_xxx_0.declare_sample_delay(0)
        self.fec_extended_tagged_encoder_0_0_0 = fec.extended_tagged_encoder(encoder_obj_list=polar_encoder_tagged_2, puncpat=puncpat, lentagname="packet_len", mtu=1500)
        self.fec_extended_tagged_encoder_0_0 = fec.extended_tagged_encoder(encoder_obj_list=polar_encoder_tagged, puncpat=puncpat, lentagname="packet_len", mtu=1500)
        self.fec_extended_tagged_decoder_0_0_0 = self.fec_extended_tagged_decoder_0_0_0 = fec_extended_tagged_decoder_0_0_0 = fec.extended_tagged_decoder(decoder_obj_list=polar_decoder_sc_2, ann=None, puncpat=puncpat, integration_period=10000, lentagname='payload_len', mtu=1500)
        self.fec_extended_tagged_decoder_0_0 = self.fec_extended_tagged_decoder_0_0 = fec_extended_tagged_decoder_0_0 = fec.extended_tagged_decoder(decoder_obj_list=polar_decoder_sc, ann=None, puncpat=puncpat, integration_period=10000, lentagname='payload_len', mtu=1500)
        self.digital_symbol_sync_xx_1 = digital.symbol_sync_cc(
            digital.TED_SIGNAL_TIMES_SLOPE_ML,
            sps,
            0.045/4,
            1.0,
            1.0,
            1.5,
            1,
            const.base(),
            digital.IR_PFB_MF,
            nfilts,
            rrc_taps)
        self.digital_map_bb_0_0_0_0 = digital.map_bb([-1, 1])
        self.digital_map_bb_0_0_0 = digital.map_bb([-1, 1])
        self.digital_diff_encoder_bb_0_0 = digital.diff_encoder_bb(4)
        self.digital_diff_encoder_bb_0 = digital.diff_encoder_bb(4)
        self.digital_diff_decoder_bb_0_0_0_0_0 = digital.diff_decoder_bb(4)
        self.digital_diff_decoder_bb_0_0_0_0 = digital.diff_decoder_bb(4)
        self.digital_crc32_bb_0_0 = digital.crc32_bb(False, "packet_len", True)
        self.digital_crc32_bb_0 = digital.crc32_bb(False, "packet_len", True)
        self.digital_correlate_access_code_xx_ts_0_0 = digital.correlate_access_code_bb_ts('00011000111000101001111001000101',
          0, 'payload_len')
        self.digital_correlate_access_code_xx_ts_0 = digital.correlate_access_code_bb_ts('11100001010110101110100010010011',
          0, 'payload_len')
        self.digital_constellation_receiver_cb_0 = digital.constellation_receiver_cb(const, phase_bw/4, -0.5, 0.5)
        self.digital_chunks_to_symbols_xx_0_0 = digital.chunks_to_symbols_bc(const2.points(), 1)
        self.digital_chunks_to_symbols_xx_0 = digital.chunks_to_symbols_bc(const1.points(), 1)
        self.demonstrator_dispersion_meas_0 = demonstrator.dispersion_meas(const, int(samp_rate), int(samp_rate))
        self.demonstrator_crc32_check_0_0_0 = demonstrator.crc32_check(10000, 120*4, 1)
        self.demonstrator_crc32_check_0_0 = demonstrator.crc32_check(10000, 120*4, 2)
        self.demonstrator_constellation_joint_decoder_0_0 = demonstrator.constellation_joint_decoder(const, const, const, 2)
        self.demonstrator_constellation_joint_decoder_0 = demonstrator.constellation_joint_decoder(const, const, const, 1)
        self.blocks_vector_source_x_1_0 = blocks.vector_source_b([24, 226, 158, 69,1,0,1,0], True, 1, [])
        self.blocks_vector_source_x_1 = blocks.vector_source_b([225,90,232,147,1,0,1,0], True, 1, [])
        self.blocks_unpack_k_bits_bb_0_0 = blocks.unpack_k_bits_bb(2)
        self.blocks_unpack_k_bits_bb_0 = blocks.unpack_k_bits_bb(2)
        self.blocks_tagged_stream_to_pdu_0_0_0 = blocks.tagged_stream_to_pdu(blocks.byte_t, 'payload_len')
        self.blocks_tagged_stream_to_pdu_0_0 = blocks.tagged_stream_to_pdu(blocks.byte_t, 'payload_len')
        self.blocks_tag_gate_0_0 = blocks.tag_gate(gr.sizeof_char * 1, False)
        self.blocks_tag_gate_0_0.set_single_key("")
        self.blocks_tag_gate_0 = blocks.tag_gate(gr.sizeof_char * 1, False)
        self.blocks_tag_gate_0.set_single_key("")
        self.blocks_stream_to_tagged_stream_0_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, 116, "packet_len")
        self.blocks_stream_to_tagged_stream_0 = blocks.stream_to_tagged_stream(gr.sizeof_char, 1, 116, "packet_len")
        self.blocks_stream_mux_0_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_stream_mux_0 = blocks.stream_mux(gr.sizeof_char*1, [8, Lp+4])
        self.blocks_repack_bits_bb_0_1_0_2 = blocks.repack_bits_bb(1, 8, 'payload_len', False, gr.GR_MSB_FIRST)
        self.blocks_repack_bits_bb_0_1_0_1_0 = blocks.repack_bits_bb(8, 1, "packet_len", False, gr.GR_MSB_FIRST)
        self.blocks_repack_bits_bb_0_1_0_1 = blocks.repack_bits_bb(8, 1, "packet_len", False, gr.GR_MSB_FIRST)
        self.blocks_repack_bits_bb_0_1_0_0_0_0 = blocks.repack_bits_bb(1, 8, "packet_len", False, gr.GR_MSB_FIRST)
        self.blocks_repack_bits_bb_0_1_0_0_0 = blocks.repack_bits_bb(1, 8, "packet_len", False, gr.GR_MSB_FIRST)
        self.blocks_repack_bits_bb_0_1_0 = blocks.repack_bits_bb(1, 8, 'payload_len', False, gr.GR_MSB_FIRST)
        self.blocks_packed_to_unpacked_xx_0_0 = blocks.packed_to_unpacked_bb(2, gr.GR_MSB_FIRST)
        self.blocks_packed_to_unpacked_xx_0 = blocks.packed_to_unpacked_bb(2, gr.GR_MSB_FIRST)
        self.blocks_null_sink_0_0_1 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_0_0_0 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_0_0 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_0 = blocks.null_sink(gr.sizeof_char*1)
        self.blocks_multiply_const_vxx_1 = blocks.multiply_const_cc(1)
        self.blocks_multiply_const_vxx_0_0 = blocks.multiply_const_cc(0.1)
        self.blocks_multiply_const_vxx_0 = blocks.multiply_const_cc(1/(1+p2))
        self.blocks_moving_average_xx_0_0 = blocks.moving_average_ff(100000, 0.00001, 4000, 1)
        self.blocks_moving_average_xx_0 = blocks.moving_average_ff(100000, 0.00001, 4000, 1)
        self.blocks_complex_to_mag_squared_0_0 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_squared_0 = blocks.complex_to_mag_squared(1)
        self.blocks_char_to_float_2_0_0 = blocks.char_to_float(1, 1)
        self.blocks_char_to_float_2_0 = blocks.char_to_float(1, 1)
        self.blocks_add_xx_0_0 = blocks.add_vcc(1)
        self.blocks_add_xx_0 = blocks.add_vcc(1)
        self.analog_random_source_x_0_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 256, 10000000))), True)
        self.analog_random_source_x_0 = blocks.vector_source_b(list(map(int, numpy.random.randint(0, 256, 10000000))), True)
        self.analog_noise_source_x_0 = analog.noise_source_c(analog.GR_GAUSSIAN, sigma*np.sqrt(sps), 0)
        self.analog_agc_xx_0_0_0 = analog.agc_cc(1e-4, mod_avg*a, 1.0)
        self.analog_agc_xx_0_0_0.set_max_gain(65536)



        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.blocks_tagged_stream_to_pdu_0_0, 'pdus'), (self.demonstrator_crc32_check_0_0_0, 'in'))
        self.msg_connect((self.blocks_tagged_stream_to_pdu_0_0_0, 'pdus'), (self.demonstrator_crc32_check_0_0, 'in'))
        self.connect((self.analog_agc_xx_0_0_0, 0), (self.blocks_complex_to_mag_squared_0, 0))
        self.connect((self.analog_agc_xx_0_0_0, 0), (self.digital_symbol_sync_xx_1, 0))
        self.connect((self.analog_noise_source_x_0, 0), (self.blocks_multiply_const_vxx_1, 0))
        self.connect((self.analog_random_source_x_0, 0), (self.blocks_stream_to_tagged_stream_0, 0))
        self.connect((self.analog_random_source_x_0_0, 0), (self.blocks_stream_to_tagged_stream_0_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.blocks_complex_to_mag_squared_0_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.pfb_arb_resampler_xxx_0, 0))
        self.connect((self.blocks_add_xx_0, 0), (self.qtgui_const_sink_x_1, 0))
        self.connect((self.blocks_add_xx_0_0, 0), (self.blocks_multiply_const_vxx_0_0, 0))
        self.connect((self.blocks_char_to_float_2_0, 0), (self.fec_extended_tagged_decoder_0_0, 0))
        self.connect((self.blocks_char_to_float_2_0_0, 0), (self.fec_extended_tagged_decoder_0_0_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0, 0), (self.blocks_moving_average_xx_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_0, 0), (self.blocks_moving_average_xx_0_0, 0))
        self.connect((self.blocks_moving_average_xx_0, 0), (self.qtgui_number_sink_0, 0))
        self.connect((self.blocks_moving_average_xx_0_0, 0), (self.qtgui_number_sink_0_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0, 0), (self.uhd_usrp_sink_0_0, 0))
        self.connect((self.blocks_multiply_const_vxx_0_0, 0), (self.blocks_multiply_const_vxx_0, 0))
        self.connect((self.blocks_multiply_const_vxx_1, 0), (self.blocks_add_xx_0_0, 0))
        self.connect((self.blocks_packed_to_unpacked_xx_0, 0), (self.digital_diff_encoder_bb_0, 0))
        self.connect((self.blocks_packed_to_unpacked_xx_0_0, 0), (self.digital_diff_encoder_bb_0_0, 0))
        self.connect((self.blocks_repack_bits_bb_0_1_0, 0), (self.blocks_tagged_stream_to_pdu_0_0, 0))
        self.connect((self.blocks_repack_bits_bb_0_1_0_0_0, 0), (self.blocks_stream_mux_0, 1))
        self.connect((self.blocks_repack_bits_bb_0_1_0_0_0_0, 0), (self.blocks_stream_mux_0_0, 1))
        self.connect((self.blocks_repack_bits_bb_0_1_0_1, 0), (self.fec_extended_tagged_encoder_0_0, 0))
        self.connect((self.blocks_repack_bits_bb_0_1_0_1_0, 0), (self.fec_extended_tagged_encoder_0_0_0, 0))
        self.connect((self.blocks_repack_bits_bb_0_1_0_2, 0), (self.blocks_tagged_stream_to_pdu_0_0_0, 0))
        self.connect((self.blocks_stream_mux_0, 0), (self.blocks_packed_to_unpacked_xx_0, 0))
        self.connect((self.blocks_stream_mux_0_0, 0), (self.blocks_packed_to_unpacked_xx_0_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0, 0), (self.digital_crc32_bb_0, 0))
        self.connect((self.blocks_stream_to_tagged_stream_0_0, 0), (self.digital_crc32_bb_0_0, 0))
        self.connect((self.blocks_tag_gate_0, 0), (self.digital_diff_decoder_bb_0_0_0_0, 0))
        self.connect((self.blocks_tag_gate_0_0, 0), (self.digital_diff_decoder_bb_0_0_0_0_0, 0))
        self.connect((self.blocks_unpack_k_bits_bb_0, 0), (self.digital_correlate_access_code_xx_ts_0, 0))
        self.connect((self.blocks_unpack_k_bits_bb_0_0, 0), (self.digital_correlate_access_code_xx_ts_0_0, 0))
        self.connect((self.blocks_vector_source_x_1, 0), (self.blocks_stream_mux_0, 0))
        self.connect((self.blocks_vector_source_x_1_0, 0), (self.blocks_stream_mux_0_0, 0))
        self.connect((self.demonstrator_constellation_joint_decoder_0, 0), (self.blocks_tag_gate_0, 0))
        self.connect((self.demonstrator_constellation_joint_decoder_0_0, 0), (self.blocks_tag_gate_0_0, 0))
        self.connect((self.digital_chunks_to_symbols_xx_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.digital_chunks_to_symbols_xx_0_0, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.digital_constellation_receiver_cb_0, 0), (self.blocks_null_sink_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 1), (self.blocks_null_sink_0_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 2), (self.blocks_null_sink_0_0_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 3), (self.blocks_null_sink_0_0_1, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.demonstrator_constellation_joint_decoder_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.demonstrator_constellation_joint_decoder_0_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.demonstrator_dispersion_meas_0, 0))
        self.connect((self.digital_constellation_receiver_cb_0, 4), (self.qtgui_const_sink_x_0, 0))
        self.connect((self.digital_correlate_access_code_xx_ts_0, 0), (self.digital_map_bb_0_0_0, 0))
        self.connect((self.digital_correlate_access_code_xx_ts_0_0, 0), (self.digital_map_bb_0_0_0_0, 0))
        self.connect((self.digital_crc32_bb_0, 0), (self.blocks_repack_bits_bb_0_1_0_1, 0))
        self.connect((self.digital_crc32_bb_0_0, 0), (self.blocks_repack_bits_bb_0_1_0_1_0, 0))
        self.connect((self.digital_diff_decoder_bb_0_0_0_0, 0), (self.blocks_unpack_k_bits_bb_0, 0))
        self.connect((self.digital_diff_decoder_bb_0_0_0_0_0, 0), (self.blocks_unpack_k_bits_bb_0_0, 0))
        self.connect((self.digital_diff_encoder_bb_0, 0), (self.digital_chunks_to_symbols_xx_0, 0))
        self.connect((self.digital_diff_encoder_bb_0_0, 0), (self.digital_chunks_to_symbols_xx_0_0, 0))
        self.connect((self.digital_map_bb_0_0_0, 0), (self.blocks_char_to_float_2_0, 0))
        self.connect((self.digital_map_bb_0_0_0_0, 0), (self.blocks_char_to_float_2_0_0, 0))
        self.connect((self.digital_symbol_sync_xx_1, 0), (self.digital_constellation_receiver_cb_0, 0))
        self.connect((self.fec_extended_tagged_decoder_0_0, 0), (self.blocks_repack_bits_bb_0_1_0, 0))
        self.connect((self.fec_extended_tagged_decoder_0_0_0, 0), (self.blocks_repack_bits_bb_0_1_0_2, 0))
        self.connect((self.fec_extended_tagged_encoder_0_0, 0), (self.blocks_repack_bits_bb_0_1_0_0_0, 0))
        self.connect((self.fec_extended_tagged_encoder_0_0_0, 0), (self.blocks_repack_bits_bb_0_1_0_0_0_0, 0))
        self.connect((self.pfb_arb_resampler_xxx_0, 0), (self.blocks_add_xx_0_0, 1))
        self.connect((self.pfb_arb_resampler_xxx_0, 0), (self.qtgui_sink_x_1, 0))
        self.connect((self.uhd_usrp_source_0_0, 0), (self.analog_agc_xx_0_0_0, 0))
        self.connect((self.uhd_usrp_source_0_0, 0), (self.qtgui_sink_x_1_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "noma16_rot_hardware_coded")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_frame_size(self):
        return self.frame_size

    def set_frame_size(self, frame_size):
        self.frame_size = frame_size
        self.set_n_info_bits(self.frame_size * 8)

    def get_puncpat(self):
        return self.puncpat

    def set_puncpat(self, puncpat):
        self.puncpat = puncpat

    def get_p2(self):
        return self.p2

    def set_p2(self, p2):
        self.p2 = p2
        self.set_sp2(np.sqrt(self.p2))
        self.blocks_multiply_const_vxx_0.set_k(1/(1+self.p2))

    def get_sp2(self):
        return self.sp2

    def set_sp2(self, sp2):
        self.sp2 = sp2
        self.set_d2( self.sp2*1/np.sqrt(2))

    def get_d2(self):
        return self.d2

    def set_d2(self, d2):
        self.d2 = d2

    def get_d(self):
        return self.d

    def set_d(self, d):
        self.d = d

    def get_const_base(self):
        return self.const_base

    def set_const_base(self, const_base):
        self.const_base = const_base

    def get_block_size(self):
        return self.block_size

    def set_block_size(self, block_size):
        self.block_size = block_size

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

    def get_polar_config(self):
        return self.polar_config

    def set_polar_config(self, polar_config):
        self.polar_config = polar_config

    def get_p16(self):
        return self.p16

    def set_p16(self, p16):
        self.p16 = p16
        self.set_pavg16(np.sum(np.abs(self.p16)**2)/len(self.p16))
        self.set_pconst16(self.p16/np.sqrt(self.pavg16))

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
        self.set_rrc_taps(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0/float(self.sps), self.excess_bw, 11*self.sps*self.nfilts))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))
        self.analog_noise_source_x_0.set_amplitude(self.sigma*np.sqrt(self.sps))
        self.pfb_arb_resampler_xxx_0.set_rate(self.sps)

    def get_sigma2(self):
        return self.sigma2

    def set_sigma2(self, sigma2):
        self.sigma2 = sigma2
        self.set_sigma(np.sqrt(self.sigma2))

    def get_rot02(self):
        return self.rot02

    def set_rot02(self, rot02):
        self.rot02 = rot02
        self.set_rot2(np.exp(self.rot02 * 1j))

    def get_polar_decoder_sc(self):
        return self.polar_decoder_sc

    def set_polar_decoder_sc(self, polar_decoder_sc):
        self.polar_decoder_sc = polar_decoder_sc

    def get_points_const(self):
        return self.points_const

    def set_points_const(self, points_const):
        self.points_const = points_const
        self.set_mod_avg(np.sum(np.abs(self.points_const))/len(self.points_const))
        self.set_pavg(np.sum(np.abs(self.points_const)**2)/len(self.points_const))

    def get_pavg16(self):
        return self.pavg16

    def set_pavg16(self, pavg16):
        self.pavg16 = pavg16
        self.set_pconst16(self.p16/np.sqrt(self.pavg16))

    def get_p1(self):
        return self.p1

    def set_p1(self, p1):
        self.p1 = p1
        self.set_sp1(np.sqrt(self.p1))

    def get_nfilts(self):
        return self.nfilts

    def set_nfilts(self, nfilts):
        self.nfilts = nfilts
        self.set_rrc_taps(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0/float(self.sps), self.excess_bw, 11*self.sps*self.nfilts))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))

    def get_n_info_bits(self):
        return self.n_info_bits

    def set_n_info_bits(self, n_info_bits):
        self.n_info_bits = n_info_bits

    def get_excess_bw(self):
        return self.excess_bw

    def set_excess_bw(self, excess_bw):
        self.excess_bw = excess_bw
        self.set_rrc_taps(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0/float(self.sps), self.excess_bw, 11*self.sps*self.nfilts))
        self.set_rrc_taps_tx(firdes.root_raised_cosine(self.nfilts, self.nfilts, 1.0, self.excess_bw, 11*self.sps*self.nfilts))

    def get_timing_loop_bw(self):
        return self.timing_loop_bw

    def set_timing_loop_bw(self, timing_loop_bw):
        self.timing_loop_bw = timing_loop_bw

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
        self.qtgui_sink_x_1_0.set_frequency_range(0, self.samp_rate)
        self.uhd_usrp_sink_0_0.set_samp_rate(self.samp_rate)
        self.uhd_usrp_source_0_0.set_samp_rate(self.samp_rate)

    def get_rrc_taps_tx(self):
        return self.rrc_taps_tx

    def set_rrc_taps_tx(self, rrc_taps_tx):
        self.rrc_taps_tx = rrc_taps_tx
        self.pfb_arb_resampler_xxx_0.set_taps(self.rrc_taps_tx)

    def get_rrc_taps(self):
        return self.rrc_taps

    def set_rrc_taps(self, rrc_taps):
        self.rrc_taps = rrc_taps

    def get_rot2(self):
        return self.rot2

    def set_rot2(self, rot2):
        self.rot2 = rot2

    def get_rot1(self):
        return self.rot1

    def set_rot1(self, rot1):
        self.rot1 = rot1

    def get_rot04(self):
        return self.rot04

    def set_rot04(self, rot04):
        self.rot04 = rot04

    def get_rot01(self):
        return self.rot01

    def set_rot01(self, rot01):
        self.rot01 = rot01

    def get_polar_encoder_tagged_2(self):
        return self.polar_encoder_tagged_2

    def set_polar_encoder_tagged_2(self, polar_encoder_tagged_2):
        self.polar_encoder_tagged_2 = polar_encoder_tagged_2

    def get_polar_encoder_tagged(self):
        return self.polar_encoder_tagged

    def set_polar_encoder_tagged(self, polar_encoder_tagged):
        self.polar_encoder_tagged = polar_encoder_tagged

    def get_polar_decoder_sc_2(self):
        return self.polar_decoder_sc_2

    def set_polar_decoder_sc_2(self, polar_decoder_sc_2):
        self.polar_decoder_sc_2 = polar_decoder_sc_2

    def get_phase_bw(self):
        return self.phase_bw

    def set_phase_bw(self, phase_bw):
        self.phase_bw = phase_bw

    def get_pconst16(self):
        return self.pconst16

    def set_pconst16(self, pconst16):
        self.pconst16 = pconst16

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
        self.analog_agc_xx_0_0_0.set_reference(self.mod_avg*self.a)

    def get_gain_tx(self):
        return self.gain_tx

    def set_gain_tx(self, gain_tx):
        self.gain_tx = gain_tx
        self.uhd_usrp_sink_0_0.set_gain(self.gain_tx, 0)

    def get_gain_rx(self):
        return self.gain_rx

    def set_gain_rx(self, gain_rx):
        self.gain_rx = gain_rx
        self.uhd_usrp_source_0_0.set_gain(self.gain_rx, 0)

    def get_freq(self):
        return self.freq

    def set_freq(self, freq):
        self.freq = freq

    def get_eq_gain(self):
        return self.eq_gain

    def set_eq_gain(self, eq_gain):
        self.eq_gain = eq_gain

    def get_dispersion(self):
        return self.dispersion

    def set_dispersion(self, dispersion):
        self.dispersion = dispersion

    def get_const_qpsk(self):
        return self.const_qpsk

    def set_const_qpsk(self, const_qpsk):
        self.const_qpsk = const_qpsk

    def get_const1_qpsk(self):
        return self.const1_qpsk

    def set_const1_qpsk(self, const1_qpsk):
        self.const1_qpsk = const1_qpsk

    def get_const(self):
        return self.const

    def set_const(self, const):
        self.const = const

    def get_arity(self):
        return self.arity

    def set_arity(self, arity):
        self.arity = arity

    def get_a(self):
        return self.a

    def set_a(self, a):
        self.a = a
        self.analog_agc_xx_0_0_0.set_reference(self.mod_avg*self.a)

    def get_Lp(self):
        return self.Lp

    def set_Lp(self, Lp):
        self.Lp = Lp



def argument_parser():
    parser = ArgumentParser()
    parser.add_argument(
        "--frame-size", dest="frame_size", type=intx, default=120,
        help="Set Frame Size [default=%(default)r]")
    return parser


def main(top_block_cls=noma16_rot_hardware_coded, options=None):
    if options is None:
        options = argument_parser().parse_args()

    if StrictVersion("4.5.0") <= StrictVersion(Qt.qVersion()) < StrictVersion("5.0.0"):
        style = gr.prefs().get_string('qtgui', 'style', 'raster')
        Qt.QApplication.setGraphicsSystem(style)
    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls(frame_size=options.frame_size)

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
