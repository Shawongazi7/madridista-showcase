/**
 * gallery.js - JavaScript for handling gallery functionality
 * Real Madrid History Showcase
 * v1.0 - May 2025
 */

document.addEventListener('DOMContentLoaded', function() {
  // Initialize Isotope for gallery filtering
  const galleryContainer = document.querySelector('.gallery-container');
  let iso;

  if (galleryContainer) {
    iso = new Isotope(galleryContainer, {
      itemSelector: '.gallery-item',
      layoutMode: 'fitRows',
      percentPosition: true
    });

    // Filter gallery items when filter buttons are clicked
    const filterButtons = document.querySelectorAll('.gallery-filter button');
    filterButtons.forEach(button => {
      button.addEventListener('click', function() {
        filterButtons.forEach(btn => btn.classList.remove('active'));
        this.classList.add('active');
        const filterValue = this.getAttribute('data-filter');
        iso.arrange({ filter: filterValue });
      });
    });
  }

  // Initialize PhotoSwipe
  initPhotoSwipeFromDOM('.gallery-container');

  // Show caption on hover
  const galleryItems = document.querySelectorAll('.gallery-item');
  galleryItems.forEach(item => {
    const link = item.querySelector('.gallery-link');
    const caption = item.querySelector('.gallery-caption');
    
    if (link && caption) {
      link.addEventListener('mouseenter', function() {
        caption.style.transform = 'translateY(0)';
        caption.style.opacity = '1';
      });
      
      link.addEventListener('mouseleave', function() {
        caption.style.transform = 'translateY(100%)';
        caption.style.opacity = '0';
      });
    }
  });

  /**
   * Initialize PhotoSwipe from DOM elements
   * @param {string} gallerySelector - Selector for the gallery container
   */
  function initPhotoSwipeFromDOM(gallerySelector) {
    // Parse slide data (url, title, size) from DOM elements
    function parseThumbnailElements(el) {
      const thumbElements = el.querySelectorAll('.gallery-item:not([style*="display: none"])');
      const items = [];
      
      // Loop through all gallery items that are visible
      for(let i = 0; i < thumbElements.length; i++) {
        const figureEl = thumbElements[i];
        const linkEl = figureEl.querySelector('.gallery-link');
        const imgEl = linkEl.querySelector('img');
        const captionEl = figureEl.querySelector('.gallery-caption');
        
        // Create slide object
        const item = {
          src: linkEl.getAttribute('href'),
          w: imgEl.naturalWidth || 1200,
          h: imgEl.naturalHeight || 800,
          title: captionEl ? captionEl.innerHTML : '',
          el: figureEl // save link to element for getThumbBoundsFn
        };
        
        items.push(item);
      }
      
      return items;
    }

    // Find nearest parent element
    function closest(el, fn) {
      return el && (fn(el) ? el : closest(el.parentNode, fn));
    }

    // Handle when a gallery item is clicked
    function onThumbnailsClick(e) {
      e = e || window.event;
      e.preventDefault ? e.preventDefault() : e.returnValue = false;

      const clickedElement = e.target || e.srcElement;
      
      // Find closest .gallery-item parent
      const clickedGalleryItem = closest(clickedElement, function(el) {
        return el.classList.contains('gallery-item');
      });

      if (!clickedGalleryItem) return;
      
      // Find index of clicked item
      const clickedGallery = clickedGalleryItem.parentNode;
      const visibleItems = clickedGallery.querySelectorAll('.gallery-item:not([style*="display: none"])');
      const visibleIndex = Array.from(visibleItems).indexOf(clickedGalleryItem);
      
      if (visibleIndex >= 0) {
        openPhotoSwipe(visibleIndex, clickedGallery);
      }
      return false;
    }

    // Parse picture index and gallery index from URL hash
    function photoswipeParseHash() {
      const hash = window.location.hash.substring(1);
      const params = {};
      
      if (hash.length < 5) {
        return params;
      }
      
      const vars = hash.split('&');
      for (let i = 0; i < vars.length; i++) {
        if (!vars[i]) {
          continue;
        }
        const pair = vars[i].split('=');
        if (pair.length < 2) {
          continue;
        }
        params[pair[0]] = pair[1];
      }
      
      if (params.gid) {
        params.gid = parseInt(params.gid, 10);
      }
      
      return params;
    }

    // Open PhotoSwipe
    function openPhotoSwipe(index, galleryElement, disableAnimation) {
      const pswpElement = document.querySelector('.pswp');
      const items = parseThumbnailElements(galleryElement);
      
      // Define options
      const options = {
        index: parseInt(index, 10),
        galleryUID: galleryElement.getAttribute('data-pswp-uid') || 1,
        getThumbBoundsFn: function(index) {
          const thumbnail = items[index].el.querySelector('img');
          const pageYScroll = window.pageYOffset || document.documentElement.scrollTop;
          const rect = thumbnail.getBoundingClientRect();
          
          return {x: rect.left, y: rect.top + pageYScroll, w: rect.width};
        },
        showHideOpacity: true,
        history: false,
        shareButtons: [
          {id:'facebook', label:'Share on Facebook', url:'https://www.facebook.com/sharer/sharer.php?u={{url}}'},
          {id:'twitter', label:'Tweet', url:'https://twitter.com/intent/tweet?text={{text}}&url={{url}}'},
          {id:'pinterest', label:'Pin it', url:'http://www.pinterest.com/pin/create/button/?url={{url}}&media={{image_url}}&description={{text}}'},
          {id:'download', label:'Download image', url:'{{raw_image_url}}', download:true}
        ],
        bgOpacity: 0.85,
        spacing: 0.12,
        tapToClose: true,
        tapToToggleControls: true,
        clickToCloseNonZoomable: true,
        indexIndicatorSep: ' / ',
        captionEl: true,
        fullscreenEl: true,
        zoomEl: true,
        shareEl: true,
        counterEl: true,
        arrowEl: true,
        preloaderEl: true
      };
      
      // PhotoSwipe opened from URL
      if (disableAnimation) {
        options.showAnimationDuration = 0;
      }
      
      // Initialize PhotoSwipe
      const gallery = new PhotoSwipe(pswpElement, PhotoSwipeUI_Default, items, options);
      gallery.init();
    }

    // Add click handler to all gallery items
    const galleryElements = document.querySelectorAll(gallerySelector);
    for (let i = 0; i < galleryElements.length; i++) {
      galleryElements[i].setAttribute('data-pswp-uid', i + 1);
      galleryElements[i].onclick = onThumbnailsClick;
    }

    // Check if URL has hash and open gallery if needed
    const hashData = photoswipeParseHash();
    if (hashData.pid && hashData.gid) {
      openPhotoSwipe(hashData.pid, galleryElements[hashData.gid - 1]);
    }
  }
});