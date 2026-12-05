// Drawing settings for the 48 polyhedra. What each setting does: README.md.
const P = window.POLYHEDRA_CONFIG = {};

P['{3,3}'] = {
  model: 'hug',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{3,4}'] = {
  model: 'hug',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{4,3}'] = {
  model: 'hug',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{3,5}'] = {
  model: 'hug',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{5,3}'] = {
  model: 'hug',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{5,5/2}'] = {
  model: 'step',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  step: 0.01,
};

P['{5/2,5}'] = {
  model: 'hug',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{3,5/2}'] = {
  model: 'step',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  step: 0.015,
};

P['{5/2,3}'] = {
  model: 'hug',
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{4,3}_3'] = {
  model: 'petrie',
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,4}_3'] = {
  model: 'petrie',
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,3}_4'] = {
  model: 'petrie',
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{10,5}'] = {
  model: 'petrie',
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{10,3}'] = {
  model: 'petrie',
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,5/2}'] = {
  model: 'step',
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  step: 0.01,
};

P['{6,5}'] = {
  model: 'petrie',
  strand: 0.02,
  edge: 0.01,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{10/3,5/2}'] = {
  model: 'step',
  strand: 0.02,
  edge: 0.01,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  step: 0.015,
};

P['{10/3,3}'] = {
  model: 'petrie',
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{4,4}'] = {
  cells: 31,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
};

P['{3,6}'] = {
  cells: 54,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
};

P['{6,3}'] = {
  cells: 26,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
};

P['{oo,4}_4'] = {
  cells: 31,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,6}_3'] = {
  cells: 54,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,3}_6'] = {
  cells: 26,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{4,4}#{}'] = {
  cells: 31,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{4,4}#{oo}'] = {
  cells: 31,
  layers: 7,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{3,6}#{}'] = {
  cells: 54,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{3,6}#{oo}'] = {
  cells: 54,
  layers: 7,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,3}#{}'] = {
  cells: 26,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,3}#{oo}'] = {
  cells: 26,
  layers: 7,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,4}_4#{}'] = {
  cells: 31,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,4}_4#{oo}'] = {
  cells: 31,
  layers: 7,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,6}_3#{}'] = {
  cells: 54,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,6}_3#{oo}'] = {
  cells: 54,
  layers: 7,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,3}_6#{}'] = {
  cells: 26,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,3}_6#{oo}'] = {
  cells: 26,
  layers: 7,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,6|3}'] = {
  cells: 110,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
};

P['{6,4|4}'] = {
  cells: 96,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
};

P['{4,6|4}'] = {
  cells: 84,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
};

P['{oo,6}_6,3'] = {
  cells: 110,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,4}_6,4'] = {
  cells: 96,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,6}_4,4'] = {
  cells: 84,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,6}_4'] = {
  cells: 37,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{4,6}_6'] = {
  cells: 37,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{6,4}_6'] = {
  cells: 64,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.06,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,4}_.,*3'] = {
  cells: 64,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,3}^(a)'] = {
  radius: 5,
  strand: 0.02,
  edge: 0.02,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};

P['{oo,3}^(b)'] = {
  radius: 5,
  strand: 0.02,
  edge: 0.015,
  dot: 0.04,
  marker: 0.04,
  ball: 0.04,
  faint: 0.01,
  cross: 0.4,
  weave: 0,
};
