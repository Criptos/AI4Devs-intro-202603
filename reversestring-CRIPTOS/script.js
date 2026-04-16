document.addEventListener('DOMContentLoaded', () => {
    const inputString = document.getElementById('inputString');
    const reverseBtn = document.getElementById('reverseBtn');
    const resultText = document.getElementById('resultText');
    const skeleton = document.getElementById('skeleton');

    // Function to reverse string
    const reverseString = (str) => {
        return str.split('').reverse().join('');
    };

    // Ripple effect implementation
    const createRipple = (event) => {
        const button = event.currentTarget;
        const circle = document.createElement("span");
        const diameter = Math.max(button.clientWidth, button.clientHeight);
        const radius = diameter / 2;

        circle.style.width = circle.style.height = `${diameter}px`;
        circle.style.left = `${event.clientX - button.offsetLeft - radius}px`;
        circle.style.top = `${event.clientY - button.offsetTop - radius}px`;
        circle.classList.add("ripple");

        const ripple = button.getElementsByClassName("ripple")[0];

        if (ripple) {
            ripple.remove();
        }

        button.appendChild(circle);
    };

    const handleReverse = () => {
        const value = inputString.value.trim();
        
        if (!value) {
            resultText.textContent = "Please enter some text";
            resultText.classList.add('show');
            return;
        }

        // UX: "Speed is the main feature, Motion is the guide."
        // We simulate a small "staged loading" and "skeleton" to follow ux.spec 1.1
        
        resultText.classList.remove('show');
        skeleton.classList.remove('hidden');

        // Predictive UX / Optimistic UI: Usually for server calls, 
        // but here we use the skeleton for 300ms to show the "Motion"
        setTimeout(() => {
            const reversed = reverseString(value);
            
            skeleton.classList.add('hidden');
            resultText.textContent = reversed;
            resultText.classList.add('show');
            
            // Haptic feedback (simulated for web if supported)
            if (window.navigator && window.navigator.vibrate) {
                window.navigator.vibrate(10);
            }
        }, 300); // 300ms transition as per spec 2.2
    };

    reverseBtn.addEventListener('click', (e) => {
        createRipple(e);
        handleReverse();
    });

    // Enter key support
    inputString.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            handleReverse();
        }
    });

    // Pre-fetching simulation on hover (ux.spec 1.2)
    let hoverTimer;
    reverseBtn.addEventListener('mouseenter', () => {
        hoverTimer = setTimeout(() => {
            console.log("Pre-fetching logic or resources...");
            // In a real app, we might start a background task or fetch data here
        }, 150);
    });

    reverseBtn.addEventListener('mouseleave', () => {
        clearTimeout(hoverTimer);
    });
});
