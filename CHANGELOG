# Changelog

Sudoku - A simple GUI Sudoku game/tool designed in core Python. The intent being
to explore the mathematical harmony of Sudoku and matrix processing.

## [0.1.8][DEV] - 2026-10-17

### Changed

- Finalized GUI::toggle_peers().
- Developed GUI::show/hide_peers().
- Revised pseudo structure of self.grid to auto-generated default grid.
- Organized "debug" drop-down 

## [0.1.7][DEV] - 2026-10-16

### Added

- self.peers - Local definition of list to track peer image ID's.
- __draw_peers__() - Drawing method to generate all peer images 1-9 for each 
  unit.
- toggle_peer() - As described.
- show_peers() - Useful methods for easily managing displayed peers. 
- hide_peers() /

### Changed

- Revised callback for Right-Click event to call self.toggle_peer()

## [0.1.6][DEV] - 2026-10-13

### Added
- GUI::xy2grid() - A method for converting click event coords to a numeric grid
  value of xy. Used in translating click event to cell image display.
- GUI::toggle_cand() - Appropriate fashion of toggling managing candidates in 
  peer cells.
- GUI::show_peer() and hide_peer() respectively; controlling methods for peer
  selection.

### Changed
- Clarified debug output statements for easy identification of method.
- Replaced GUI::show/hide_cand() with GUI::toggle_cand() on user level 
  instances of candidate population.
- Generalized GUI::show/hide_cand() to more of a debug feature. May be 
  deprecated.
- Clarified distrinction of GUI::grid_x and GUI::grid_y to GUI::grid_height and
  GUI::grid_width.
- Draw candidate images in state="hidden" by default

## [0.1.5][DEV] - 2026-10-12

### Added

- Introduced structure for callback handling between CustomWidget() and GUI()
- Added excellent code reference ./sandbox/Sudoku Generator Algorithm Example.py
  for later development of solving algorithm.

## [0.1.4][DEV] - 2026-10-12

### Changed
- Adapted offset of popup to prevent drawing outside of the canvas.
- Ghost popup bug resolved by tracking the popups ID in the public self.wid and
  destroying the old widget upon a new click event.
- Defined public scope for window width/height variables of popup dimensions.

## [0.1.3][DEV] - 2026-10-12

### Added
- CustomPopup() widget - Incorporated results from experimenting with a custom
  widget for a grid like popup to select peers/candidates.
  Includes class CustomPopup():
    - popup()
	- left_click()
	- highlight_block()
	- popup_destroy()
	
### Changed
- Decided to formally branch development into a DEV branch as to not lose 
  progress.
- Began steps to refine appropriate functionality of data transfer and callback 
  handling between GUI() and CustomPopup().

## [0.1.2][DEV] - 2026-10-09

### Added
- cand_menu - Right-Click drop down menu for peer candidate number selection.
- cand_menu event handling.
- right_click() - Supporting methods for right click candidate selection.
- right_click_actn() - ^^^ Ditto.

### Changed
- self.grid GUI method to self.grid_gui as to avoid conflict in naming 
  convention with self.grid matrix array.

## [0.1.1][DEV] - 2026-10-08

### Added

- GUI::candidates[][][] - 3 Dimensional array for use in displaying candidate
  selections.

### Changed

- GUI::__draw_candidates__() - Integrated self.candidates list population and 
  numeric step tracking for list reference.
- GUI::show_cands() - Encorporated use of TAGS in image elements to show/hide.
  GUI::hide_cands() /

## [0.1.0][DEV] - 2026-10-07

### Added

- GUI::__draw_candidates__(): Final code for candidate image generation and 
  refinement of code to adjust for 3px line, separating units.
  
### Changed

- Reorganized Generator() class in cli_matrix.pyw.
  
## [0.0.5][DEV] - 2026-10-07

### Added

- GUI::debug_(): - Method used to experiment with candidate drawing.
- grid[] - Rough matrix placeholder for future design of grid peer tracking.

### Changed

- Numerous changes to GUI::debug_() in development of proper candidate image 
  drawing.

## [0.0.4][DEV] - 2026-10-01

### Changed

- Added options for rough "road map" in File menu layout and functionality.
- Developed crude functionality of drawing candidate images in units.

## [0.0.3][DEV] - 2026-09-26

### Added

- ./img
  - All candidate and peer images for GUI drawing.
  - Font Dimensions.xcf for dimensional index/layout.
- GUI.pyw:
  - cand_img[] and peer_img[] image arrays.
  - Began File menu structuring.

## Changed

- Refined drawing of the grid lines and unit separators on Sudoku grid.

## [0.0.2][DEV] - 2026-09-23

### Added

- __gui__(): Restructuring GUI code for maturity.
- __draw_grid__(): tk.Canvas layout and Sudoku grid drawing.
- ./sandbox - Experiments with different solving algorithms.

## [0.0.1][DEV] - 2026-07-12

### Added

- Generator() class (cli_matrix.pyw): A class to provide processing functions 
  for Sudoku.
  - offset_cascade(): Experiment in creating a dynamic sudoku map generator.
  - populate_matrix(): Supportive code for populating/generating the matrix.
  - print_matrix(): Supportive display code for rendering easier to read matrix
					data.
- ./sandbox - A general sandbox area for experimenting with solving methodology
  and procedure.
- GUI() class (gui.pyw): Basic GUI structure.

[0.1.8][DEV]: 
[0.1.7][DEV]: d8a063560c4e94bf032799a5a9627c112547ac2d
[0.1.6][DEV]: 4648740b165a098650c228c5d047f35e4ae0e0fa
[0.1.5][DEV]: c7661f3f8f597435ed92b1335f9f3c61ff803954
[0.1.4][DEV]: dec52f05a68b3aa73384ecdb38515c4773d3f2f0
[0.1.3][DEV]: 923110ae6b30e6758c063c087d09a504ef8e0eed
[0.1.2][DEV]: b6ecd55e03163fcb0e330cbc869366f096cdfbcc
[0.1.1][DEV]: 6c1879faacb07cc2e6e833502c9e02ad7f35525b
[0.1.0][DEV]: 7a0068ba1f0078ff5a8ff3559d67d8ad2e0e0713
[0.0.5][DEV]: 46a72d2807a0f8d51faff9c3988649fe235e1ed4
[0.0.4][DEV]: e278f220bacaf02079d6df8aca266290c67f7ae7
[0.0.3][DEV]: 965783919ace19a0e4beabb380c57ac5bee2f228
[0.0.2][DEV]: 90ac656edc602cf658a57151dfc7ee3e0f1d6b5c
[0.0.1][DEV]: 8309c8bc22d9fe2fc3dd32e1c69d635d09d74250