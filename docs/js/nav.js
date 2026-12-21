// The theme shows a nav section as a plain caption over an always-open list.
// Turn the บทความ caption into a folding header: the arrow folds the post list,
// the text opens the blog index. The list starts open on blog pages only.
document.addEventListener("DOMContentLoaded", function () {
  var home = document.querySelector(".wy-side-nav-search a");
  var base = home ? home.getAttribute("href").replace(/index\.html$/, "") : "./";
  if (!/\/$/.test(base)) base += "/";
  document.querySelectorAll(".wy-menu-vertical p.caption").forEach(function (cap) {
    if (cap.textContent.trim() !== "บทความ") return;
    var list = cap.nextElementSibling;
    var inBlog = /\/blog\//.test(location.pathname);
    cap.textContent = "";
    cap.className += " blog-header" + (inBlog ? " in-blog" : "");

    var toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "blog-toggle";
    toggle.setAttribute("aria-label", "แสดงหรือซ่อนรายการบทความ");

    var link = document.createElement("a");
    link.href = base + "blog/";
    link.textContent = "บทความ";

    cap.appendChild(toggle);
    cap.appendChild(link);
    list.classList.add("blog-list");

    function set(open) {
      list.style.display = open ? "" : "none";
      toggle.textContent = open ? "⊟" : "⊞";
      toggle.setAttribute("aria-expanded", open);
    }
    set(inBlog);
    toggle.addEventListener("click", function () {
      set(list.style.display === "none");
    });
  });
});
