var op15Next=a5Next;a5Next=function(l){
 if(l.id==='OP15')return '<section class="card mt noprint"><h3>Revise o caminho da PEC</h3><p>Quem propõe, quem vota e quem promulga?</p><div class="row"><button class="btn" type="button" data-act="lesson" data-id="OP14">Voltar à Aula 14</button><button class="btn" type="button" data-act="reviewlesson" data-id="OP15">Revisar cartões da Aula 15</button></div></section>';
 var h=op15Next(l);return l.id==='OP14'?h.replace('Próxima aula: emendas à Constituição — art. 60, ainda em preparação.','<button class="btn primary small" type="button" data-act="lesson" data-id="OP15">Próxima aula: emendas à Constituição</button>'):h
};
function op15Counts(h){return h.replace('14 aulas disponíveis','15 aulas disponíveis').replace('168 questões autorais · 112 cartões','180 questões autorais · 120 cartões').replace('Aulas 1 a 14: arts. 44 a 59, com conexões identificadas. Próxima aula: emendas à Constituição, art. 60.','Aulas 1 a 15: arts. 44 a 60, com conexões identificadas. O processo legislativo continua.').replace('arts. 44 a 59','arts. 44 a 60')}
var op15Pane=powPane;powPane=function(){return op15Counts(op15Pane())};
var op15Overview=dcOverview;dcOverview=function(){return op15Counts(op15Overview())};
var op15Sources=ACT.powsources;ACT.powsources=function(){var open=openModal;openModal=function(h){open(h.replace('Recorte do item Poder Legislativo','Aula 15: emendas à Constituição, art. 60. Recorte do item Poder Legislativo'))};try{op15Sources()}finally{openModal=open}};
