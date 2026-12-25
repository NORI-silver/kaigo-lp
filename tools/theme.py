"""見た目。白い背景を守る。色と書体はここだけで決める。"""
BASE='''*{box-sizing:border-box}html{color-scheme:only light;background:#fff;-webkit-text-size-adjust:100%}body{margin:0;background:#fff;color:var(--ink);font:400 17px/1.95 var(--f);font-feature-settings:"palt"}
a{color:var(--ac);text-underline-offset:4px;text-decoration-thickness:1px}.w{max-width:1080px;margin:0 auto;padding:0 22px}main>*{max-width:700px}main>.full{max-width:none}
header .w{display:flex;flex-wrap:wrap;align-items:center;gap:0 26px;padding-top:14px;padding-bottom:14px}header a{color:inherit;text-decoration:none;font-size:15px;display:inline-flex;align-items:center;min-height:44px}header a:hover{text-decoration:underline}@media(max-width:560px){header .w{gap:0 20px}header .b{flex:0 0 100%;min-height:36px}}header .b{font-family:var(--hf);font-weight:var(--hw);font-size:20px;margin-right:auto}
h1,h2,h3{font-family:var(--hf);font-weight:var(--hw);text-wrap:balance;word-break:auto-phrase}h1{font-size:clamp(33px,8.4vw,58px);line-height:1.32;margin:44px 0 20px;max-width:none}h2{font-size:clamp(25px,5.4vw,33px);line-height:1.45;margin:84px 0 18px}h3{font-size:20px;line-height:1.55;margin:34px 0 6px}p{margin:0 0 18px}
ul,ol{padding-left:1.35em;margin:0 0 20px}li{margin:8px 0}li::marker{color:var(--ac);font-weight:700}.t{overflow-x:auto;margin:0 0 24px;border-top:2px solid var(--ink)}table{border-collapse:collapse;width:100%;font-size:16px;line-height:1.7}th,td{text-align:left;vertical-align:top;padding:14px 16px 14px 0;border-bottom:1px solid var(--ln)}th{font-weight:700}tr:first-child th{font-size:14px;color:var(--sub);font-weight:400;padding-block:9px}td.r,th.r{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.k{margin:30px 0 26px;font-size:19px;line-height:1.85}.k>p:first-child{font-weight:700;font-size:16px;color:var(--ac);margin-bottom:6px}
.n{font-size:15px;line-height:1.8;color:var(--sub)}.n a{color:inherit}.go{display:inline-flex;align-items:center;min-height:58px;padding:0 32px;background:var(--ac);color:#fff;text-decoration:none;font-weight:700;margin:8px 0 18px;border-radius:6px}.go:hover{background:var(--ink)}
.cards a{display:block;border-top:2px solid var(--ink);padding:18px 0 26px;text-decoration:none;color:var(--sub);font-size:16px}.cards b{display:block;font:var(--hw) 22px/1.5 var(--hf);color:var(--ink);margin-bottom:4px}.cards a:hover b{color:var(--ac)}main>.cards{max-width:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:0 32px}
select{font:inherit;min-height:54px;padding:0 14px;border:2px solid var(--ink);background:#fff;color:var(--ink);border-radius:6px;width:100%;max-width:22em}button,input[type=date],input[type=text],input[type=number]{font:inherit;min-height:54px;padding:0 18px;border:2px solid var(--ink);background:#fff;color:var(--ink);border-radius:6px;max-width:100%}button{cursor:pointer;font-weight:700;padding:0 26px}button:hover{background:var(--ink);color:#fff}
footer{margin-top:110px;padding:26px 0 50px;font-size:15px;color:var(--sub)}footer .w{border-top:1px solid var(--ln);padding-top:26px}footer p{max-width:640px}footer a{color:inherit}:focus-visible{outline:3px solid var(--ac);outline-offset:4px}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}'''
G='<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=%s&display=swap">'
HEAD=G%'Zen+Old+Mincho:wght@700;900&family=Zen+Kaku+Gothic+New:wght@400;700'
CSS=BASE+''':root{--ink:#241d19;--ac:#b0401a;--sub:#6a605a;--ln:#e6dfd9;--tint:#fbf3ee;--f:"Zen Kaku Gothic New","Hiragino Sans","Yu Gothic",sans-serif;--hf:"Zen Old Mincho","Hiragino Mincho ProN","Yu Mincho",serif;--hw:900}
.hero{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:34px 64px;align-items:center;padding-top:22px}.hero h1{margin:0 0 20px;font-size:clamp(35px,4.7vw,58px)}@media(max-width:860px){.hero{grid-template-columns:minmax(0,1fr)}.hero h1{font-size:clamp(34px,9.4vw,48px)}}
.days svg{display:block;width:100%;height:auto;max-width:440px}.days text{font-family:var(--f)}
/* 行程表の道具 */
.q{border:0;padding:0;margin:0 0 30px;min-width:0}.q legend{font:var(--hw) 21px/1.5 var(--hf);padding:0;margin-bottom:10px}.q small{display:block;font:400 15px/1.7 var(--f);color:var(--sub)}
.ch{display:grid;gap:10px}.ch label{display:block;cursor:pointer;position:relative}.ch input{position:absolute;opacity:0;inset:0;width:100%;height:100%;margin:0;cursor:pointer}.ch span{display:block;border:2px solid var(--ln);border-radius:6px;padding:13px 16px;line-height:1.6;font-weight:700}.ch span small{font-weight:400}.ch input:checked+span{border-color:var(--ink);background:var(--ink);color:#fff}.ch input:checked+span small{color:#e9ddd6}.ch input:focus-visible+span{outline:3px solid var(--ac);outline-offset:3px}
@media(min-width:620px){.ch.two{grid-template-columns:1fr 1fr}}
.sub{margin-top:12px}.sub label{display:block;font-size:15px;color:var(--sub);margin-bottom:4px}
#out{margin-top:56px}#out[hidden]{display:none}.lead{font-size:19px;line-height:1.85}
.ph{border-top:3px solid var(--ink);margin-top:54px;padding-top:14px}.ph h2{margin:0 0 2px;font-size:clamp(24px,5.6vw,31px)}.ph .by{color:var(--ac);font-weight:700;margin:0 0 6px}
.tk{border-bottom:1px solid var(--ln);padding:18px 0 14px}.tk>label{display:grid;grid-template-columns:30px 1fr;gap:12px;cursor:pointer;align-items:start}.tk>label input{width:26px;height:26px;margin:4px 0 0;accent-color:var(--ac)}.tk>label b{font-size:19px;line-height:1.6}.tk .bd{margin:8px 0 0 42px}.tk .bd p{margin:0 0 10px}.tk .bd ul{margin:0 0 10px}.tk.done>label b{text-decoration:line-through;color:var(--sub)}.tk.done .bd{display:none}.tk summary{cursor:pointer;color:var(--ac);font-weight:700;font-size:16px;min-height:44px;display:flex;align-items:center;gap:6px;list-style:none}.tk summary::-webkit-details-marker{display:none}.tk summary::before{content:'＋';font-weight:700}.tk details[open]>summary::before{content:'－'}.tk details[open]>summary{margin-bottom:4px}
@media(max-width:480px){.tk .bd{margin-left:0}}
.say{background:var(--tint);border-left:4px solid var(--ac);padding:12px 16px;margin:0 0 12px;line-height:1.8}.say i{display:block;font-style:normal;font-size:14px;color:var(--ac);font-weight:700}
@media(max-width:640px){.hk tr{display:grid;grid-template-columns:36% 1fr;border-bottom:1px solid var(--ln)}.hk th,.hk td{border:0}.hk tr:first-child>:nth-child(3){display:none}.hk td:nth-child(3){grid-column:2;padding-top:0}.hk td:nth-child(2){padding-right:0}}
.tel{white-space:nowrap;display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 18px;border:2px solid var(--ac);border-radius:6px;font-weight:700;text-decoration:none;margin:0 8px 8px 0}
.act{display:flex;flex-wrap:wrap;gap:12px;margin:34px 0 10px}.note{background:var(--tint);padding:16px 18px;margin:22px 0;border-radius:6px}
.bars{margin:26px 0 8px}.bars div{display:grid;grid-template-columns:5.5em 1fr;gap:12px;align-items:center;margin:10px 0}.bars i{display:block;height:34px;background:var(--ac);border-radius:0 4px 4px 0;min-width:4px}.bars span{display:flex;align-items:center;gap:12px;font-weight:700}.bars b{white-space:nowrap}
@media print{header,footer,.act,form,.go,.tk summary{display:none!important}body{font-size:12pt;line-height:1.6}.tk{break-inside:avoid}#out{margin-top:0}}'''
def days():
    """93日を、1週間を1行にして並べた図。節目の日だけ色をつける。"""
    marks={1:'1日目　相談の電話を2本',14:'14日目まで　要介護認定を申請',30:'30日ごろ　結果の目安',93:'93日　介護休業の上限'}
    o='';lab=''
    for d in range(1,94):
        c=(d-1)%7;r=(d-1)//7;x=16+c*25;y=16+r*25
        if d in marks:
            o+=f'<circle cx="{x}" cy="{y}" r="10" fill="#b0401a"/>'
            ly={1:16,14:16+25*1,30:16+25*4,93:16+25*13}[d]
            lab+=f'<path d="M{x+13} {y}H196" stroke="#b0401a" stroke-width="1.5"/><text x="202" y="{ly+6}" font-size="15" font-weight="700" fill="#241d19">{marks[d]}</text>'
        else:o+=f'<circle cx="{x}" cy="{y}" r="8.5" fill="#fff" stroke="#d9cfc7" stroke-width="1.6"/>'
    return f'<div class="days"><svg viewBox="0 0 440 360" role="img" aria-label="93日を1週間ごとに並べた図。1日目に相談の電話、14日目までに要介護認定の申請、30日ごろに結果の目安、93日が介護休業の上限">{o}{lab}</svg></div>'
DAYS=days()
