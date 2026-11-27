# 90% of Devs Miss This 4-Line Memory Leak 🧠💥 | Closures & Event Listeners (Code & Chill #04)
# Senior Rule: Global listeners hold closure references forever unless explicitly removed.

# --- ❌ SILENT RAM LEAK (Zombie Closure) ---
useEffect(() => {
  window.addEventListener('resize', () => {
    setWidth(window.innerWidth);
  });
}, []); // Never garbage collected! 💥

# --- ✅ CLEAN TEARDOWN (Zero Leaks) ---
useEffect(() => {
  const onResize = () => setWidth(window.innerWidth);
  window.addEventListener('resize', onResize);
  return () => window.removeEventListener('resize', onResize);
}, []); // Freed on unmount ⚡
