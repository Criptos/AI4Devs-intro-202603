Este es el documento de especificación de UX (**ux.spec**) diseñado para una aplicación de alto rendimiento. Se enfoca en los principios de **Material Design 3 (M3)** pero con un enfoque agresivo en **Motion Design** y **Optimización de Carga**.

Copia y pega el siguiente contenido en tu archivo `ux.spec`:

---

```markdown
# UX Specification: Modern & Fast Material UI
**Project:** [Nombre del Proyecto]
**Version:** 1.0.0
**Lead Engineer:** Andres Tello
**Core Principle:** "Speed is the main feature, Motion is the guide."

---

## 1. Estrategia de Carga y Rendimiento (Perceived Performance)
Para lograr una sensación de "carga instantánea", la UX debe priorizar la disponibilidad de contenido sobre la carga completa del DOM.

### 1.1 Estados de Carga
* **Skeleton Screens:** Prohibido el uso de spinners de pantalla completa. Se utilizarán esqueletos pulsantes que repliquen la estructura exacta de los datos (Cards, Lists, Text).
    * *Animación:* Pulse suave (opacidad 0.4 a 0.8) con un ciclo de 1.5s.
* **Staged Loading:** 1. Texto (Layout estable).
    2. Imágenes (Low-res preview -> High-res con cross-fade).
    3. Interactividad (Hydration).

### 1.2 Anticipación (Predictive UX)
* **Hover Pre-fetching:** Iniciar la carga de datos cuando el usuario haga hover sobre un elemento interactivo por más de 150ms.
* **Optimistic UI:** Las acciones simples (dar like, cambiar un switch, borrar item) deben reflejarse instantáneamente en la UI antes de recibir la confirmación del servidor.

---

## 2. Motion Design (Micro-interacciones)
Las animaciones en M3 no son decorativas; sirven para expresar jerarquía y estados.

### 2.1 Curvas de Tiempo (Easings)
Se utilizarán las curvas estándar de Material 3 para naturalidad:
* **Emphasized (Standard):** `cubic-bezier(0.2, 0.0, 0, 1.0)` - Para elementos que entran y se quedan.
* **Decelerated:** `cubic-bezier(0, 0, 0, 1)` - Para entradas rápidas.
* **Accelerated:** `cubic-bezier(0.3, 0, 1, 1)` - Para salidas de elementos.

### 2.2 Duraciones Críticas
* **Micro-ajustes (Switch, Checkbox):** 100ms - 200ms.
* **Transiciones de página/navegación:** 300ms - 500ms.
* **Expansión de elementos (Cards/Modales):** 400ms.

### 2.3 Shared Element Transitions
* Al abrir un detalle desde una lista, el contenedor (imagen o card) debe "viajar" y expandirse hacia la nueva vista para mantener el contexto del usuario.

---

## 3. Arquitectura de Información & Navegación
### 3.1 Patrones de Navegación
* **Mobile:** Navigation Bar (Bottom) con máximo 5 destinos.
* **Desktop:** Navigation Rail (Lado izquierdo, colapsable) para maximizar el espacio horizontal de datos.
* **FAB (Floating Action Button):** Solo para la acción primaria absoluta de la pantalla actual.

### 3.2 Jerarquía Visual
* **Contraste de Superficies:** Uso de contenedores con bordes redondeados (`extra-large`: 28px) para separar secciones lógicas.
* **Filtros:** Siempre accesibles pero discretos (Chips con scrolling horizontal).

---

## 4. Accesibilidad & Feedback
### 4.1 Estados de Feedback
* **Haptic Feedback (Mobile):** Vibración ligera en acciones críticas (errores o confirmaciones de guardado).
* **Snackbar Notifications:** Mensajes de confirmación en la parte inferior central, duración de 4s, con acción de "Deshacer" (Undo) obligatoria en acciones destructivas.

### 4.2 Touch Targets
* Todos los elementos interactivos deben tener un área mínima de **48x48dp** para evitar errores de precisión.

---

## 5. Glosario de Animaciones CSS (Referencia rápida)

| Acción | Efecto | Duración | Curve |
| :--- | :--- | :--- | :--- |
| **Aparecer** | Fade + Slide Up (20px) | 300ms | Emphasized |
| **Click (Ripple)** | Radial expand desde el punto | 400ms | Linear |
| **Hover (Card)** | Elevación Level 2 + Scale 1.02 | 200ms | Decelerated |
| **Cerrar** | Fade Out + Scale Down (0.95) | 150ms | Accelerated |

---

## 6. Checklist de QA para UX
- [ ] ¿La página carga el primer contenido útil en menos de 1.2s?
- [ ] ¿Todas las interacciones tienen un feedback visual inmediato (Ripple o cambio de color)?
- [ ] ¿El movimiento de los elementos se siente fluido (60fps constantes)?
- [ ] ¿Hay coherencia en los radios de las esquinas (Rounding)?
```
