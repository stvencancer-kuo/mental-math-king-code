// 图标对齐检查：读取排行榜区各元素的实际 bounding rect，判断锁图标是否溢出压到 mrSeason
(function(){
  function R(sel){ var e=document.querySelector(sel); if(!e) return null; var r=e.getBoundingClientRect();
    return {sel:sel, x:Math.round(r.x), y:Math.round(r.y), w:Math.round(r.width), h:Math.round(r.height),
            bottom:Math.round(r.bottom), right:Math.round(r.right)}; }
  var out={};
  out.seasonBtn=R('#seasonBtn');
  out.mrLock=R('#seasonBtn .mrLock');
  out.mrSeason=R('#mrSeason');
  out.mrTabs=R('.mrTabs');
  // 锁底边 vs 赛季说明文字顶边：若锁底 > 文字顶，说明有重叠风险
  out.overlap = (out.mrLock && out.mrSeason)
    ? (out.mrLock.bottom > out.mrSeason.y ? 'YES(' + (out.mrLock.bottom - out.mrSeason.y) + 'px)' : 'NO')
    : 'n/a';
  out.seasonText = document.querySelector('#mrSeason') ? document.querySelector('#mrSeason').textContent : '';
  return JSON.stringify(out, null, 2);
})()
