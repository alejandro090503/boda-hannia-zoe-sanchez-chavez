import sys,re
S,U=sys.argv[1],sys.argv[2]
import subprocess
old=subprocess.run(['git','show','antes-gaceta-xv:index.html'],capture_output=True).stdout.decode('utf8')
def cut(a,b):
    i=old.index(a);j=old.index(b,i);return old[i:j]
conf=cut('/* ══════════════ CONFETI','/* ══════════════ RSVP — Panel')
rs=cut('/* ══════════════ RSVP — Panel','/* ══════════════ MENÚ FLOTANTE ══════════════ */\n(function')
me=cut('/* ══════════════ MENÚ FLOTANTE ══════════════ */\n(function','/* ══════════════ FIRMA')
conf=re.sub(r'var colors=\[.*?\]',"var colors=['#1E3A8A','#16296B','#F7E7CE','#D9BE8B','#FFFFFF']",conf)
rs=rs.replace('https://boda-hannia-zoe-sanchez-chavez.vercel.app',U).replace('Contacta a los novios','Contacta a la familia').replace('en nuestra celebración','en la velada')
rs=rs.replace("function notaPases(){","function notaPases(){$('rsvp-pases-lbl').textContent=pases===1?'pase':'pases';")
me=me.replace("var t=document.getElementById('copyToast');t.textContent='Enlace copiado';t.classList.add('show');setTimeout(function(){t.classList.remove('show');},1700);","var t=document.getElementById('elyShare');t.textContent='Copiado';setTimeout(function(){t.textContent='Compartir';},1700);")
assert 'copyToast' not in me
h=open(S+'/top.html',encoding='utf8').read().replace('@@U@@',U)
h+='<script>\n'+conf+rs+me+'</script>\n</body>\n</html>\n'
h=h.replace("+' · '",'')
open('index.html','w',encoding='utf8',newline='\n').write(h);print(len(h),'DEADLINE' in rs)
