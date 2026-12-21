var op16Next=a5Next;a5Next=function(l){
 if(l.id==='OP16')return '<section class="card mt noprint"><h3>Revise a iniciativa das leis</h3><p>Qual é o instrumento? Há reserva de iniciativa? Quem pode propor?</p><div class="row"><button class="btn" type="button" data-act="lesson" data-id="OP15">Voltar à Aula 15</button><button class="btn" type="button" data-act="reviewlesson" data-id="OP16">Revisar cartões da Aula 16</button></div></section>';
 var h=op16Next(l);return l.id==='OP15'?h.replace('</section>','<button class="btn primary small mt" type="button" data-act="lesson" data-id="OP16">Próxima aula: iniciativa das leis</button></section>'):h
};
function op16Counts(h){return h.replace('15 aulas disponíveis','16 aulas disponíveis').replace('180 questões autorais · 120 cartões','192 questões autorais · 128 cartões').replace('Aulas 1 a 15: arts. 44 a 60','Aulas 1 a 16: arts. 44 a 61').replace('arts. 44 a 60','arts. 44 a 61')}
var op16Pane=powPane;powPane=function(){return op16Counts(op16Pane())};
var op16Overview=dcOverview;dcOverview=function(){return op16Counts(op16Overview())};
var op16Sources=ACT.powsources;ACT.powsources=function(){var open=openModal;openModal=function(h){open(h.replace('Recorte do item Poder Legislativo','Aula 16: iniciativa das leis, art. 61. Recorte do item Poder Legislativo'))};try{op16Sources()}finally{openModal=open}};
