"""Embedded SVG icons rasterized at twice the requested size before scaling."""
import re

from PySide6.QtCore import QByteArray, QRectF, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap, QPalette
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QApplication

_HEX = re.compile(r"#[0-9A-Fa-f]{6}")

# one icon per live plot type (gui/resources/params_schema.json -> plot_types);
# 'link' is legacy and never offered in the combo
_SVGS = {
    'heatmap': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-112.0049 -2.8403) scale(0.4914)">'
        '<polygon points="232 17.2 232 43.2 233.3 43.2 233.3 17.2 232 17.2" fill="#d6d8eb"/>'
        '<polygon points="233.3 17.2 233.3 43.2 234.5 43.2 234.5 17.2 233.3 17.2" fill="#d6d8eb"/>'
        '<polygon points="234.5 17.2 234.5 43.2 235.7 43.2 235.7 17.2 234.5 17.2" fill="#fbfaff"/>'
        '<polygon points="235.7 17.2 235.7 43.2 237 43.2 237 17.2 235.7 17.2" fill="#b2b6d8"/>'
        '<polygon points="237 17.2 237 43.2 238.2 43.2 238.2 17.2 237 17.2" fill="#d1e9ef"/>'
        '<polygon points="238.2 17.2 238.2 43.2 239.4 43.2 239.4 17.2 238.2 17.2" fill="#d1e9ef"/>'
        '<polygon points="239.4 17.2 239.4 43.2 240.7 43.2 240.7 17.2 239.4 17.2" fill="#e6f1f7"/>'
        '<polygon points="240.7 17.2 240.7 43.2 241.9 43.2 241.9 17.2 240.7 17.2" fill="#fbfaff"/>'
        '<polygon points="241.9 17.2 241.9 43.2 243.1 43.2 243.1 17.2 241.9 17.2" fill="#d6d8eb"/>'
        '<polygon points="243.1 17.2 243.1 43.2 244.3 43.2 244.3 17.2 243.1 17.2" fill="#fbfaff"/>'
        '<polygon points="244.3 17.2 244.3 43.2 245.6 43.2 245.6 17.2 244.3 17.2" fill="#d6d8eb"/>'
        '<polygon points="245.6 17.2 245.6 43.2 246.8 43.2 246.8 17.2 245.6 17.2" fill="#b2b6d8"/>'
        '<polygon points="246.8 17.2 246.8 43.2 248 43.2 248 17.2 246.8 17.2" fill="#fbfaff"/>'
        '<polygon points="248 17.2 248 43.2 249.3 43.2 249.3 17.2 248 17.2" fill="#d6d8eb"/>'
        '<polygon points="249.3 17.2 249.3 43.2 250.5 43.2 250.5 17.2 249.3 17.2" fill="#fbfaff"/>'
        '<polygon points="250.5 17.2 250.5 43.2 251.7 43.2 251.7 17.2 250.5 17.2" fill="#d6d8eb"/>'
        '<polygon points="251.7 17.2 251.7 43.2 253 43.2 253 17.2 251.7 17.2" fill="#b2b6d8"/>'
        '<polygon points="253 17.2 253 43.2 254.2 43.2 254.2 17.2 253 17.2" fill="#b2b6d8"/>'
        '<polygon points="254.2 17.2 254.2 43.2 255.4 43.2 255.4 17.2 254.2 17.2" fill="#b2b6d8"/>'
        '<polygon points="255.4 17.2 255.4 43.2 256.7 43.2 256.7 17.2 255.4 17.2" fill="#b2b6d8"/>'
        '<polygon points="256.7 17.2 256.7 43.2 257.9 43.2 257.9 17.2 256.7 17.2" fill="#b2b6d8"/>'
        '<polygon points="257.9 17.2 257.9 43.2 259.1 43.2 259.1 17.2 257.9 17.2" fill="#8e94c5"/>'
        '<polygon points="259.1 17.2 259.1 43.2 260.4 43.2 260.4 17.2 259.1 17.2" fill="#8e94c5"/>'
        '<polygon points="260.4 17.2 260.4 43.2 261.6 43.2 261.6 17.2 260.4 17.2" fill="#d6d8eb"/>'
        '<polygon points="261.6 17.2 261.6 43.2 262.8 43.2 262.8 17.2 261.6 17.2" fill="#b2b6d8"/>'
        '<polygon points="262.8 17.2 262.8 43.2 264 43.2 264 17.2 262.8 17.2" fill="#8e94c5"/>'
        '<polygon points="264 17.2 264 43.2 265.3 43.2 265.3 17.2 264 17.2" fill="#8e94c5"/>'
        '<polygon points="265.3 17.2 265.3 43.2 266.5 43.2 266.5 17.2 265.3 17.2" fill="#8e94c5"/>'
        '<polygon points="266.5 17.2 266.5 43.2 267.7 43.2 267.7 17.2 266.5 17.2" fill="#8e94c5"/>'
        '<polygon points="267.7 17.2 267.7 43.2 269 43.2 269 17.2 267.7 17.2" fill="#d6d8eb"/>'
        '<polygon points="269 17.2 269 43.2 270.2 43.2 270.2 17.2 269 17.2" fill="#8e94c5"/>'
        '<polygon points="270.2 17.2 270.2 43.2 271.4 43.2 271.4 17.2 270.2 17.2" fill="#fbfaff"/>'
        '<polygon points="271.4 17.2 271.4 43.2 272.7 43.2 272.7 17.2 271.4 17.2" fill="#b2b6d8"/>'
        '</g></svg>'
    ),
    'highlights': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-105.1264 -21.1724) scale(0.4598)">'
        '<polygon points="233 61 233 83.3 276.5 83.3 276.5 61 233 61" fill="#007663"/>'
        '</g></svg>'
    ),
    'point': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-131.9888 -53.1966) scale(0.5618)">'
        '<circle cx="251.9" cy="109.4" r="2.1" fill="#66bd63"/>'
        '<circle cx="272" cy="128" r="2.1" fill="#66bd63"/>'
        '<circle cx="268.6" cy="122.5" r="2.1" fill="#1a9850"/>'
        '<circle cx="265.2" cy="116.5" r="2.1" fill="#1a9850"/>'
        '<circle cx="261.4" cy="109.2" r="2.1" fill="#66bd63"/>'
        '<circle cx="240.6" cy="127.9" r="2.1" fill="#1a9850"/>'
        '<circle cx="247.6" cy="114.4" r="2.1" fill="#66bd63"/>'
        '<circle cx="243.8" cy="121.6" r="2.1" fill="#1a9850"/>'
        '<circle cx="255.8" cy="104.1" r="2.1" fill="#66bd63"/>'
        '</g></svg>'
    ),
    'line': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-80.3913 -48.3986) scale(0.3623)">'
        '<line x1="227.9" y1="186.3" x2="230.3" y2="185.5" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="230.3" y1="185.5" x2="232.8" y2="185.6" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="232.8" y1="185.6" x2="235.3" y2="185.5" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="235.3" y1="185.5" x2="237.7" y2="187.6" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="237.7" y1="187.6" x2="240.2" y2="187.5" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="240.2" y1="187.5" x2="242.7" y2="184.9" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="242.7" y1="184.9" x2="245.1" y2="182.7" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="245.1" y1="182.7" x2="247.6" y2="179" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="247.6" y1="179" x2="250" y2="170.5" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="250" y1="170.5" x2="252.5" y2="160" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="252.5" y1="160" x2="255" y2="149.1" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="255" y1="149.1" x2="257.4" y2="144.7" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="257.4" y1="144.7" x2="259.9" y2="145.3" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="259.9" y1="145.3" x2="262.4" y2="154.6" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="262.4" y1="154.6" x2="264.8" y2="162.7" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="264.8" y1="162.7" x2="267.3" y2="175.1" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="267.3" y1="175.1" x2="269.7" y2="181.6" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="269.7" y1="181.6" x2="272.2" y2="186.2" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="272.2" y1="186.2" x2="274.7" y2="186.7" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="274.7" y1="186.7" x2="277.1" y2="188.7" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="277.1" y1="188.7" x2="279.6" y2="187.5" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '<line x1="279.6" y1="187.5" x2="282.1" y2="187.5" fill="none" stroke="#509280" stroke-width="4.2780"/>'
        '</g></svg>'
    ),
    'ridgeline': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-89.135 -75.0646) scale(0.3914)">'
        '<line x1="235" y1="240.6" x2="237.4" y2="242.8" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="235 240.6 237.4 242.8 237.4 247.8 235 247.8 235 240.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="237.4" y1="242.8" x2="239.9" y2="242.7" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="237.4 242.8 239.9 242.7 239.9 247.8 237.4 247.8 237.4 242.8" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="239.9" y1="242.7" x2="242.4" y2="239.9" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="239.9 242.7 242.4 239.9 242.4 247.8 239.9 247.8 239.9 242.7" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="242.4" y1="239.9" x2="244.8" y2="237.6" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="242.4 239.9 244.8 237.6 244.8 247.8 242.4 247.8 242.4 239.9" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="244.8" y1="237.6" x2="247.3" y2="233.6" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="244.8 237.6 247.3 233.6 247.3 247.8 244.8 247.8 244.8 237.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="247.3" y1="233.6" x2="249.7" y2="224.6" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="247.3 233.6 249.7 224.6 249.7 247.8 247.3 247.8 247.3 233.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="249.7" y1="224.6" x2="252.2" y2="213.4" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="249.7 224.6 252.2 213.4 252.2 247.8 249.7 247.8 249.7 224.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="252.2" y1="213.4" x2="254.7" y2="201.8" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="252.2 213.4 254.7 201.8 254.7 247.8 252.2 247.8 252.2 213.4" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="254.7" y1="201.8" x2="257.1" y2="197.1" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="254.7 201.8 257.1 197.1 257.1 247.8 254.7 247.8 254.7 201.8" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="257.1" y1="197.1" x2="259.6" y2="197.7" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="257.1 197.1 259.6 197.7 259.6 247.8 257.1 247.8 257.1 197.1" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="259.6" y1="197.7" x2="262.1" y2="207.6" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="259.6 197.7 262.1 207.6 262.1 247.8 259.6 247.8 259.6 197.7" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="262.1" y1="207.6" x2="264.5" y2="216.3" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="262.1 207.6 264.5 216.3 264.5 247.8 262.1 247.8 262.1 207.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="264.5" y1="216.3" x2="267" y2="229.5" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="264.5 216.3 267 229.5 267 247.8 264.5 247.8 264.5 216.3" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="267" y1="229.5" x2="269.4" y2="236.4" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="267 229.5 269.4 236.4 269.4 247.8 267 247.8 267 229.5" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="269.4" y1="236.4" x2="271.9" y2="241.3" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="269.4 236.4 271.9 241.3 271.9 247.8 269.4 247.8 269.4 236.4" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="271.9" y1="241.3" x2="274.4" y2="241.8" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="271.9 241.3 274.4 241.8 274.4 247.8 271.9 247.8 271.9 241.3" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="274.4" y1="241.8" x2="276.8" y2="244" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="274.4 241.8 276.8 244 276.8 247.8 274.4 247.8 274.4 241.8" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="276.8" y1="244" x2="279.3" y2="242.6" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="276.8 244 279.3 242.6 279.3 247.8 276.8 247.8 276.8 244" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '<line x1="279.3" y1="242.6" x2="281.8" y2="242.7" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="279.3 242.6 281.8 242.7 281.8 247.8 279.3 247.8 279.3 242.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6387" stroke-opacity=".9"/>'
        '</g></svg>'
    ),
    'text': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-140.9762 -160.0833) scale(0.5952)">'
        '<path d="M244.8 272.3h24.4v6.7h-8.6v26.9h-7.4v-26.9h-8.4z" fill="#251651"/>'
        '</g></svg>'
    ),
    'shape': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-166.5965 -224.0351) scale(0.7018)">'
        '<path d="M256.3,331.2c5.3,0,9.7,4.4,9.7,9.7s-4.4,9.7-9.7,9.7v-19.4Z" fill="#116a58"/>'
        '<path d="M252.7,322.1c-5.3,0-9.7,4.4-9.7,9.7s4.4,9.7,9.7,9.7v-19.4Z" fill="#bd2665"/>'
        '</g></svg>'
    ),
    'hist': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-109.5663 -171.9759) scale(0.4819)">'
        '<polygon points="231.5 395.2 231.5 400.5 233.6 400.5 233.6 395.2 231.5 395.2" fill="#8e94c5"/>'
        '<polygon points="233.6 395.2 233.6 400.5 235.7 400.5 235.7 395.2 233.6 395.2" fill="#8e94c5"/>'
        '<polygon points="235.7 396.8 235.7 400.5 237.8 400.5 237.8 396.8 235.7 396.8" fill="#8e94c5"/>'
        '<polygon points="237.8 396.8 237.8 400.5 239.9 400.5 239.9 396.8 237.8 396.8" fill="#8e94c5"/>'
        '<polygon points="239.9 394.7 239.9 400.5 241.9 400.5 241.9 394.7 239.9 394.7" fill="#8e94c5"/>'
        '<polygon points="241.9 393 241.9 400.5 244 400.5 244 393 241.9 393" fill="#b2b6d8"/>'
        '<polygon points="244 390.1 244 400.5 246 400.5 246 390.1 244 390.1" fill="#b2b6d8"/>'
        '<polygon points="246 383.5 246 400.5 248.1 400.5 248.1 383.5 246 383.5" fill="#d6d8eb"/>'
        '<polygon points="248.1 375.1 248.1 400.5 250.2 400.5 250.2 375.1 248.1 375.1" fill="#e6f1f7"/>'
        '<polygon points="250.2 366.6 250.2 400.5 252.2 400.5 252.2 366.6 250.2 366.6" fill="#d1e9ef"/>'
        '<polygon points="252.2 363 252.2 400.5 254.3 400.5 254.3 363 252.2 363" fill="#bce0e7"/>'
        '<polygon points="254.3 363.5 254.3 400.5 256.4 400.5 256.4 363.5 254.3 363.5" fill="#bce0e7"/>'
        '<polygon points="256.4 370.9 256.4 400.5 258.5 400.5 258.5 370.9 256.4 370.9" fill="#e6f1f7"/>'
        '<polygon points="258.5 377.3 258.5 400.5 260.6 400.5 260.6 377.3 258.5 377.3" fill="#fbfaff"/>'
        '<polygon points="260.6 387 260.6 400.5 262.6 400.5 262.6 387 260.6 387" fill="#d6d8eb"/>'
        '<polygon points="262.6 392.1 262.6 400.5 264.7 400.5 264.7 392.1 262.6 392.1" fill="#b2b6d8"/>'
        '<polygon points="264.7 395.7 264.7 400.5 266.8 400.5 266.8 395.7 264.7 395.7" fill="#8e94c5"/>'
        '<polygon points="266.8 396.2 266.8 400.5 268.8 400.5 268.8 396.2 266.8 396.2" fill="#8e94c5"/>'
        '<polygon points="268.8 397.8 268.8 400.5 270.9 400.5 270.9 397.8 268.8 397.8" fill="#8e94c5"/>'
        '<polygon points="270.9 396.8 270.9 400.5 273 400.5 273 396.8 270.9 396.8" fill="#8e94c5"/>'
        '</g></svg>'
    ),
    'PairWiseLink': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-57.6757 -106.902) scale(0.2703)">'
        '<path d="M224.9,426.5c16.4,36.1,32.7,36.1,49.1,0" fill="none" stroke="#bd2665" stroke-width="4.8100"/>'
        '<path d="M241.9,426.3c16.4,33,32.7,33,49.1,0" fill="none" stroke="#116a58" stroke-width="4.8100"/>'
        '<line x1="221.3" y1="426.6" x2="294.3" y2="426.4" fill="none" stroke="#24485b" stroke-width="3.5150" stroke-miterlimit="10"/>'
        '</g></svg>'
    ),
    'PairWiseLinkV2': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-56.419 -114.7095) scale(0.2635)">'
        '<path d="M225.8,467.6c16.4,36.1,32.7,36.1,49.1,0" fill="none" stroke="#bd2665" stroke-width="4.9335"/>'
        '<path d="M242.8,467.5c16.4,33,32.7,33,49.1,0" fill="none" stroke="#116a58" stroke-width="4.9335"/>'
        '<line x1="222.2" y1="467.8" x2="254.3" y2="467.8" fill="none" stroke="#24485b" stroke-width="3.6053" stroke-miterlimit="10"/>'
        '<line x1="265" y1="467.1" x2="297.1" y2="467.1" fill="none" stroke="#24485b" stroke-width="3.6053" stroke-miterlimit="10"/>'
        '</g></svg>'
    ),
    'LinkS': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-74.675 -160.0886) scale(0.3342)">'
        '<path d="M229.9,500.5h3.4c1.8,4.8,10.8,9.4,27.1,14.2,16.2,4.8,25.2,9.4,27.1,14.2h-2.2c-1.9-4.8-11-9.4-27.6-14.2-16.6-4.8-25.8-9.4-27.6-14.2h0Z" fill="#c72470" stroke="#c72470" stroke-width="3.8902"/>'
        '<path d="M286.6,501h2.2c-1.8,4.8-10.8,9.4-27.1,14.2-16.2,4.8-25.2,9.4-27.1,14.2h-2.2c1.8-4.8,10.8-9.4,27.1-14.2s25.2-9.4,27.1-14.2Z" fill="#116a58" stroke="#116a58" stroke-width="5.0" stroke-opacity="1"/>'
        '</g></svg>'
    ),
    'heatmapAnimated': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-112.742 -267.4595) scale(0.4914)">'
        '<polygon points="233.5 555.7 233.5 581.7 234.8 581.7 234.8 555.7 233.5 555.7" fill="#d6d8eb"/>'
        '<polygon points="234.8 555.7 234.8 581.7 236 581.7 236 555.7 234.8 555.7" fill="#d6d8eb"/>'
        '<polygon points="236 555.7 236 581.7 237.2 581.7 237.2 555.7 236 555.7" fill="#fbfaff"/>'
        '<polygon points="237.2 555.7 237.2 581.7 238.5 581.7 238.5 555.7 237.2 555.7" fill="#b2b6d8"/>'
        '<polygon points="238.5 555.7 238.5 581.7 239.7 581.7 239.7 555.7 238.5 555.7" fill="#d1e9ef"/>'
        '<polygon points="239.7 555.7 239.7 581.7 240.9 581.7 240.9 555.7 239.7 555.7" fill="#d1e9ef"/>'
        '<polygon points="240.9 555.7 240.9 581.7 242.2 581.7 242.2 555.7 240.9 555.7" fill="#e6f1f7"/>'
        '<polygon points="242.2 555.7 242.2 581.7 243.4 581.7 243.4 555.7 242.2 555.7" fill="#fbfaff"/>'
        '<polygon points="243.4 555.7 243.4 581.7 244.6 581.7 244.6 555.7 243.4 555.7" fill="#d6d8eb"/>'
        '<polygon points="244.6 555.7 244.6 581.7 245.8 581.7 245.8 555.7 244.6 555.7" fill="#fbfaff"/>'
        '<polygon points="245.8 555.7 245.8 581.7 247.1 581.7 247.1 555.7 245.8 555.7" fill="#d6d8eb"/>'
        '<polygon points="247.1 555.7 247.1 581.7 248.3 581.7 248.3 555.7 247.1 555.7" fill="#b2b6d8"/>'
        '<polygon points="248.3 555.7 248.3 581.7 249.5 581.7 249.5 555.7 248.3 555.7" fill="#fbfaff"/>'
        '<polygon points="249.5 555.7 249.5 581.7 250.8 581.7 250.8 555.7 249.5 555.7" fill="#d6d8eb"/>'
        '<polygon points="250.8 555.7 250.8 581.7 252 581.7 252 555.7 250.8 555.7" fill="#fbfaff"/>'
        '<polygon points="252 555.7 252 581.7 253.2 581.7 253.2 555.7 252 555.7" fill="#d6d8eb"/>'
        '<polygon points="253.2 555.7 253.2 581.7 254.5 581.7 254.5 555.7 253.2 555.7" fill="#b2b6d8"/>'
        '<polygon points="254.5 555.7 254.5 581.7 255.7 581.7 255.7 555.7 254.5 555.7" fill="#b2b6d8"/>'
        '<polygon points="255.7 555.7 255.7 581.7 256.9 581.7 256.9 555.7 255.7 555.7" fill="#b2b6d8"/>'
        '<polygon points="256.9 555.7 256.9 581.7 258.2 581.7 258.2 555.7 256.9 555.7" fill="#b2b6d8"/>'
        '<polygon points="258.2 555.7 258.2 581.7 259.4 581.7 259.4 555.7 258.2 555.7" fill="#b2b6d8"/>'
        '<polygon points="259.4 555.7 259.4 581.7 260.6 581.7 260.6 555.7 259.4 555.7" fill="#8e94c5"/>'
        '<polygon points="260.6 555.7 260.6 581.7 261.9 581.7 261.9 555.7 260.6 555.7" fill="#8e94c5"/>'
        '<polygon points="261.9 555.7 261.9 581.7 263.1 581.7 263.1 555.7 261.9 555.7" fill="#d6d8eb"/>'
        '<polygon points="263.1 555.7 263.1 581.7 264.3 581.7 264.3 555.7 263.1 555.7" fill="#b2b6d8"/>'
        '<polygon points="264.3 555.7 264.3 581.7 265.5 581.7 265.5 555.7 264.3 555.7" fill="#8e94c5"/>'
        '<polygon points="265.5 555.7 265.5 581.7 266.8 581.7 266.8 555.7 265.5 555.7" fill="#8e94c5"/>'
        '<polygon points="266.8 555.7 266.8 581.7 268 581.7 268 555.7 266.8 555.7" fill="#8e94c5"/>'
        '<polygon points="268 555.7 268 581.7 269.2 581.7 269.2 555.7 268 555.7" fill="#8e94c5"/>'
        '<polygon points="269.2 555.7 269.2 581.7 270.5 581.7 270.5 555.7 269.2 555.7" fill="#d6d8eb"/>'
        '<polygon points="270.5 555.7 270.5 581.7 271.7 581.7 271.7 555.7 270.5 555.7" fill="#8e94c5"/>'
        '<polygon points="271.7 555.7 271.7 581.7 272.9 581.7 272.9 555.7 271.7 555.7" fill="#fbfaff"/>'
        '<polygon points="272.9 555.7 272.9 581.7 274.2 581.7 274.2 555.7 272.9 555.7" fill="#b2b6d8"/>'
        '<circle cx="255.2" cy="569.5" r="9.1" fill="none" stroke="#24485b" stroke-width="1.9332"/>'
        '<polygon points="253.4 576 253.4 563 260.3 569.8 253.4 576" fill="#24485b"/>'
        '</g></svg>'
    ),
    'histAnimated': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-86.9824 -228.2153) scale(0.3914)">'
        '<line x1="229.5" y1="631.9" x2="231.9" y2="634.1" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="229.5 631.9 231.9 634.1 231.9 639.1 229.5 639.1 229.5 631.9" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="231.9" y1="634.1" x2="234.4" y2="634" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="231.9 634.1 234.4 634 234.4 639.1 231.9 639.1 231.9 634.1" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="234.4" y1="634" x2="236.9" y2="631.2" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="234.4 634 236.9 631.2 236.9 639.1 234.4 639.1 234.4 634" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="236.9" y1="631.2" x2="239.3" y2="628.9" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="236.9 631.2 239.3 628.9 239.3 639.1 236.9 639.1 236.9 631.2" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="239.3" y1="628.9" x2="241.8" y2="624.9" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="239.3 628.9 241.8 624.9 241.8 639.1 239.3 639.1 239.3 628.9" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="241.8" y1="624.9" x2="244.2" y2="615.9" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="241.8 624.9 244.2 615.9 244.2 639.1 241.8 639.1 241.8 624.9" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="244.2" y1="615.9" x2="246.7" y2="604.7" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="244.2 615.9 246.7 604.7 246.7 639.1 244.2 639.1 244.2 615.9" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="246.7" y1="604.7" x2="249.2" y2="593.1" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="246.7 604.7 249.2 593.1 249.2 639.1 246.7 639.1 246.7 604.7" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="249.2" y1="593.1" x2="251.6" y2="588.4" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="249.2 593.1 251.6 588.4 251.6 639.1 249.2 639.1 249.2 593.1" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<polygon points="251.6 588.4 254.1 589 254.1 639.1 251.6 639.1 251.6 588.4" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="254.1" y1="589" x2="256.6" y2="598.9" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="254.1 589 256.6 598.9 256.6 639.1 254.1 639.1 254.1 589" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="256.6" y1="598.9" x2="259" y2="607.6" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="256.6 598.9 259 607.6 259 639.1 256.6 639.1 256.6 598.9" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="259" y1="607.6" x2="261.5" y2="620.8" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="259 607.6 261.5 620.8 261.5 639.1 259 639.1 259 607.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="261.5" y1="620.8" x2="263.9" y2="627.7" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="261.5 620.8 263.9 627.7 263.9 639.1 261.5 639.1 261.5 620.8" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="263.9" y1="627.7" x2="266.4" y2="632.6" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="263.9 627.7 266.4 632.6 266.4 639.1 263.9 639.1 263.9 627.7" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="266.4" y1="632.6" x2="268.9" y2="633.1" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="266.4 632.6 268.9 633.1 268.9 639.1 266.4 639.1 266.4 632.6" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="268.9" y1="633.1" x2="271.3" y2="635.3" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="268.9 633.1 271.3 635.3 271.3 639.1 268.9 639.1 268.9 633.1" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="271.3" y1="635.3" x2="273.8" y2="633.9" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="271.3 635.3 273.8 633.9 273.8 639.1 271.3 639.1 271.3 635.3" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<line x1="273.8" y1="633.9" x2="276.3" y2="634" fill="none" stroke="#acc088" stroke-width="0.7665"/>'
        '<polygon points="273.8 633.9 276.3 634 276.3 639.1 273.8 639.1 273.8 633.9" fill="#acc088" fill-opacity=".7" stroke="#acc088" stroke-width="0.6388" stroke-opacity=".9"/>'
        '<circle cx="252.2" cy="627.5" r="9.1" fill="none" stroke="#24485b" stroke-width="2.4273"/>'
        '<polygon points="250.4 634 250.4 621 257.3 627.8 250.4 634" fill="#24485b"/>'
        '</g></svg>'
    ),
    'highlightsAnimated': (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
        '<g transform="translate(-105.6322 -295.4253) scale(0.4598)">'
        '<polygon points="234.1 657.5 234.1 679.8 277.6 679.8 277.6 657.5 234.1 657.5" fill="#007663"/>'
        '<circle cx="253.9" cy="668.7" r="9.1" fill="none" stroke="#24485b" stroke-width="2.0663"/>'
        '<polygon points="252.2 675.2 252.2 662.2 259 669 252.2 675.2" fill="#24485b"/>'
        '</g></svg>'
    ),
}


_CACHE = {}


def _lift_dark_colors(doc):
    """Lift dark strokes/fills toward white (a dark popup swallows them)."""

    def _adj(m):
        c = QColor(m.group(0))
        if c.lightness() < 90:
            c = c.lighter(175)
        return c.name()

    return _HEX.sub(_adj, doc)


def plot_type_icon(name, size=22):
    """QIcon for a plot type (empty icon when the type has no artwork)."""
    svg = _SVGS.get(name)
    if svg is None:
        return QIcon()
    app = QApplication.instance()
    dark = (app is not None
            and app.palette().color(QPalette.Base).lightness() < 128)
    key = (name, dark, size)
    icon = _CACHE.get(key)
    if icon is None:
        doc = _lift_dark_colors(svg) if dark else svg
        renderer = QSvgRenderer(QByteArray(doc.encode("utf-8")))
        if not renderer.isValid():
            return QIcon()
        pm = QPixmap(size * 2, size * 2)
        pm.fill(Qt.transparent)
        p = QPainter(pm)
        try:
            renderer.render(p, QRectF(pm.rect()))
        finally:
            p.end()
        icon = QIcon(pm)
        _CACHE[key] = icon
    return icon


def PLOT_ICON_NAMES():
    return set(_SVGS)
