function sendHeightToParent() {
        const height = Math.max(
                document.body ? document.body.scrollHeight : 0,
                document.documentElement.scrollHeight
        );
        window.parent.postMessage({
                type: 'resize',
                height: height
        }, '*');
}

// Wait for DOM to be ready before setting up observers
document.addEventListener('DOMContentLoaded', () => {
        // Send initial height
        sendHeightToParent();

        // Set up MutationObserver
        const observer = new MutationObserver(sendHeightToParent);
        observer.observe(document.body, {
                attributes: true,
                childList: true,
                subtree: true
        });

        // Re-measure whenever layout size changes (e.g. images or fonts finish loading)
        if (typeof ResizeObserver !== 'undefined') {
                const resizeObserver = new ResizeObserver(sendHeightToParent);
                resizeObserver.observe(document.documentElement);
                if (document.body) {
                        resizeObserver.observe(document.body);
                }
        }

        // Also re-measure when each image loads
        document.querySelectorAll('img').forEach((img) => {
                if (!img.complete) {
                        img.addEventListener('load', sendHeightToParent);
                        img.addEventListener('error', sendHeightToParent);
                }
        });
});

// Listen for window resize events
window.addEventListener('resize', sendHeightToParent);

window.addEventListener('load', () => {
        window.addEventListener('message', (event) => {
                if (event.data.type === "requestResize") {
                        // Asegurarse de que los estilos estén aplicados
                        setTimeout(() => {
                                const height = document.documentElement.scrollHeight;
                                window.parent.postMessage({
                                        type: "resize",
                                        height: height
                                }, "*");
                        }, 300);
                }
        });
});