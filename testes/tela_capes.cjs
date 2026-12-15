// v5.26: telas das fichas da Portaria Capes. Uso: node testes/tela_capes.cjs <pasta de saída>
const {chromium} = require('playwright');
(async () => {
 const out = process.argv[2]; const b = await chromium.launch();
 const p = await b.newPage({viewport: {width: 390, height: 844}, deviceScaleFactor: 2});
 for (const [arq, end] of [['1_menu_capes_pos', '#pos/capes'], ['2_defesa', '#pos/capes/pos_capes_defesa'], ['3_parecerista_capes', '#profSuperior/capes/ps_capes_parecerista'], ['4_declarar_pos', '#pos/avisar/pos_declarar']]) {
  await p.goto('http://localhost:8765/' + end); await p.waitForTimeout(1500);
  await p.$$eval('details.norma', d => d.forEach(x => x.open = true));
  await p.screenshot({path: out + '/' + arq + '.png', fullPage: true});
 }
 await b.close();
})();
