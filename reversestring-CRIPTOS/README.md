# String Reverser - Material Design 3 Edition

This project is a high-performance web application designed following **Material Design 3 (M3)** principles and **Modern UX** standards. It allows users to input a string and receive its reversed version instantly with fluid animations.

## 🚀 Features

- **Material 3 UI:** Dynamic color system, standard M3 shapes (28px rounding), and Roboto typography.
- **Motion Design:** Micro-interactions using standard M3 easing curves (`cubic-bezier(0.2, 0, 0, 1)`).
- **Perceived Performance:** Implementation of Skeleton Screens to ensure a "faster than light" feel.
- **Responsive:** Optimized for both Mobile (Bottom-centric actions) and Desktop.

---

## 🧪 How to Test

### 1. Manual Testing
1.  **Open the Application:** Open the `index.html` file in any modern web browser (Chrome, Edge, Firefox, or Safari).
2.  **Enter Text:** Type any string in the input field (e.g., `AI4Devs`).
3.  **Execute Reversal:**
    *   Click the **"Reverse Now"** button.
    *   *OR* Press the **Enter** key while the input is focused.
4.  **Observe UX/UI Elements:**
    *   **Ripple Effect:** Notice the radial expansion when clicking the button.
    *   **Skeleton Screen:** A pulsating placeholder appears for 300ms before the result is shown (Staged Loading).
    *   **Result Animation:** The reversed text (`sveD4IA`) will appear with a scale-up and fade-in transition.

### 2. Functional Verification
| Input | Expected Output | Status |
| :--- | :--- | :--- |
| `Hello` | `olleH` | ✅ |
| `12345` | `54321` | ✅ |
| `A man a plan` | `nalp a nam A` | ✅ |
| *Empty* | `Please enter some text` | ✅ |

### 3. UX Specification Audit (Based on `ux.spec`)
- [x] **Skeleton Screen:** Pulse animation (0.4 to 0.8 opacity) is visible during processing.
- [x] **Ripple Effect:** Implemented on the primary FAB button.
- [x] **Easings:** CSS uses `cubic-bezier(0.2, 0.0, 0, 1.0)` for transitions.
- [x] **Hover Pre-fetching:** Check the Browser Console (`F12` -> Console) and hover over the button for >150ms to see the pre-fetch log.
- [x] **Touch Targets:** Input and Button exceed the 48x48dp requirement.

---

## 🛠️ Technology Stack
- **HTML5**
- **Vanilla CSS3** (M3 Design Tokens)
- **Vanilla JavaScript** (ES6+)
- **Google Fonts:** Roboto & Material Symbols

## 📝 Specifications Followed
- `ux.spec`: High-performance motion and loading strategy.
- `ui.spec`: Material Design 3 styling and atomic components.
- `task1.spec`: Core string reversal logic.

---
**Lead Engineer:** Andres Tello
**Version:** 1.0.0
