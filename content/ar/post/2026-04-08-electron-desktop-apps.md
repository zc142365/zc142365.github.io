---
title: "بناء تطبيقات سطح المكتب متعددة المنصات باستخدام Electron"
date: 2026-04-08T14:40:36+09:00
draft: false
tags:
  - Electron
  - TypeScript
  - React
  - Desktop
  - Vite
categories:
  - Desktop
---

## نظرة عامة

مع انتشار تطوير تطبيقات سطح المكتب (Desktop Application) باستخدام تقنيات الويب، تبرز أهمية كفاءة مجموعة أدوات التطوير (Development Stack) التي تجمع بين Electron و Vite و React و TypeScript. في السابق، كانت التعقيدات الناتجة عن إعداد Webpack وعملية فصل العمليات عند بناء بيئة Electron تشكل عائقاً أمام إنتاجية التطوير. ومع ذلك، من خلال اعتماد `electron-vite` أصبح من الممكن الاستفادة من ميزة HMR (Hot Module Replacement) الخاصة بـ Vite داخل بيئة Electron، مما يتيح تقليص وقت إعداد بيئة التطوير والتركيز بشكل أكبر على كتابة الكود.

## البنية التحتية وبيئة التطوير

يعمل Electron بناءً على بنية العمليات المتعددة (Multi-process Architecture). حيث ينقسم بوضوح إلى Main Process الذي يتحكم في صلاحيات النظام ويصل إلى API على مستوى نظام التشغيل، و Renderer Process الذي يتولى عرض واجهة المستخدم (UI).

في هذا المشروع، تم بناء البنية التحتية باستخدام مجموعة التقنيات التالية:

* **Frontend Framework**: React
* **Language**: TypeScript (لضمان سلامة الأنواع والحفاظ على اتساق البيانات بين العمليات)
* **Build Tool**: `electron-vite` (يدعم البناء السريع و HMR بناءً على Vite)
* **UI Library**: Chakra UI (لدعم التخطيط المتجاوب والوضع الداكن (Dark Mode) بناءً على سمات النظام)

ولتحقيق واجهة مستخدم دقيقة تليق بتطبيقات سطح المكتب، تم تطبيق نظام فحص أنواع صارم باستخدام TypeScript. يلعب هذا دوراً محورياً في منع عدم تطابق الأنواع الذي قد يحدث عند تبادل البيانات بين الـ Main Process والـ Renderer Process، مما يقلل من تكاليف تصحيح الأخطاء (Debugging).

## التنفيذ الأساسي: الاتصال بين العمليات (IPC)

للحفاظ على أمن وأداء تطبيق Electron، يجب تصميم الاتصال بين الـ Main Process والـ Renderer Process بشكل آمن. ولأغراض أمنية، يُنصح بعدم كشف Node.js API مباشرة للـ Renderer Process، بل استخدام سكربت `preload.js` و `contextBridge`.

إليك طريقة تنفيذ الاتصال غير المتزامن (Asynchronous) باستخدام `ipcMain.handle` و `ipcRenderer.invoke`:

```typescript
// main/index.ts (Main Process)
import { ipcMain } from 'electron'

/**
 * تسجيل معالج (handler) يستقبل الطلبات من الـ Renderer Process ويعيد إصدار Electron.
 */
ipcMain.handle('get-version', async () => {
  return process.versions.electron
})

// preload/index.ts (Preload Script)
import { contextBridge, ipcRenderer } from 'electron'

/**
 * استخدام contextBridge لعرض API معزول وآمن 
 * على كائن window الخاص بالـ Renderer Process.
 */
contextBridge.exposeInMainWorld('electronAPI', {
  getVersion: () => ipcRenderer.invoke('get-version')
})

// renderer/src/App.tsx (Renderer Process)
/**
 * استدعاء الـ API المعروض لاستقبال البيانات بشكل غير متزامن.
 */
const fetchVersion = async () => {
  try {
    const version = await window.electronAPI.getVersion()
    console.log(`Electron Version: ${version}`) 
    // Expected Output: "Electron Version: 25.0.0" (يختلف حسب الإصدار)
  } catch (error) {
    console.error('Failed to fetch version:', error)
  }
}

fetchVersion()
```

من خلال هذا الهيكل، يمكن تبادل البيانات بشكل آمن وغير متزامن (Asynchronous) دون الحاجة إلى كشف صلاحيات النظام الخاصة بالـ Main Process مباشرة للـ Renderer Process.

## تصميم القابلية للتوسع: دمج مزودي LLM متعددين

عند تطوير تطبيقات تعتمد على الذكاء الاصطناعي مثل `bolt.diy` و `Open-LLM-VTuber` ، يتطلب التصميم دعماً لمزودين مختلفين من نماذج اللغة الكبيرة (LLM). ولتغطية أكثر من 19 مزوداً مختلفاً مثل OpenAI و Anthropic و Google Gemini، قمنا بتصميم طبقة تجريد (Abstraction Layer) تعتمد على الـ Interface.

على الرغم من أن كل مزود لديه مواصفات (Specification) API مختلفة، إلا أننا حققنا المزايا التالية من خلال جعل كل مزود يرث واجهة مشتركة:

1. **تقليل الارتباط (Loose Coupling)**: فصل منطق واجهة المستخدم عن منطق استدعاء الـ API الفردي لزيادة قابلية الصيانة.
2. **القابلية للتوسع (Scalability)**: عند إضافة مزود جديد، لا نحتاج لتعديل منطق العمل الحالي أو مكونات واجهة المستخدم، بل نكتفي بإضافة تنفيذ جديد للـ Interface.
3. **الاتساق (Consistency)**: بما أن جميع المزودين يمتلكون نفس توقيع الدوال (Method Signature)، تصبح عملية الاستدعاء أكثر قابلية للتنبؤ.

## البناء والنشر

بعد الانتهاء من تطوير التطبيق، تبدأ عملية بناء متعددة المنصات (Cross-platform) تدعم Windows و macOS و Linux. نستخدم `electron-builder` لإنشاء ملفات تنفيذية (Executable) لكل نظام تشغيل، مع أتمتة عملية التغليف للنشر عبر خط أنابيب بناء منظم بواسطة `electron-vite`.

يتطلب الأمر تحسين الإعدادات لتناسب كل نظام تشغيل، مثل تكوين شريط القوائم (Menu Bar)، وطرق التحكم في النوافذ (Window Control)، وسلوك صينية النظام (System Tray)، مما يضمن تقديم تجربة مستخدم مثالية لكل منصة.

## الخاتمة

يوفر الجمع بين Electron و Vite و React و TypeScript إنتاجية عالية وأداءً ممتازاً وقابلية توسع رائعة لتطوير تطبيقات سطح المكتب. وتعد عملية تحسين بيئة التطوير عبر `electron-vite` والتصميم القائم على الـ Interface عناصر أساسية لبناء تطبيقات متعددة المنصات ذات وظائف معقدة.