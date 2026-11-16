package K;

import android.content.Context;
import android.content.res.TypedArray;
import android.os.Build;
import android.util.AttributeSet;
import android.util.Log;
import android.util.SparseArray;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewParent;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityManager;
import com.fortid.cryptowallet.R;
import java.lang.ref.WeakReference;
import java.lang.reflect.Field;
import java.util.ArrayList;
import java.util.WeakHashMap;
import p013j.C0155w;

/* JADX INFO: loaded from: classes.dex */
public abstract class J {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static WeakHashMap f401a = null;
    public static Field b = null;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static boolean f402c = false;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final int[] f403d = {R.id.accessibility_custom_action_0, R.id.accessibility_custom_action_1, R.id.accessibility_custom_action_2, R.id.accessibility_custom_action_3, R.id.accessibility_custom_action_4, R.id.accessibility_custom_action_5, R.id.accessibility_custom_action_6, R.id.accessibility_custom_action_7, R.id.accessibility_custom_action_8, R.id.accessibility_custom_action_9, R.id.accessibility_custom_action_10, R.id.accessibility_custom_action_11, R.id.accessibility_custom_action_12, R.id.accessibility_custom_action_13, R.id.accessibility_custom_action_14, R.id.accessibility_custom_action_15, R.id.accessibility_custom_action_16, R.id.accessibility_custom_action_17, R.id.accessibility_custom_action_18, R.id.accessibility_custom_action_19, R.id.accessibility_custom_action_20, R.id.accessibility_custom_action_21, R.id.accessibility_custom_action_22, R.id.accessibility_custom_action_23, R.id.accessibility_custom_action_24, R.id.accessibility_custom_action_25, R.id.accessibility_custom_action_26, R.id.accessibility_custom_action_27, R.id.accessibility_custom_action_28, R.id.accessibility_custom_action_29, R.id.accessibility_custom_action_30, R.id.accessibility_custom_action_31};

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final C0029v f404e = new C0029v();
    public static final ViewTreeObserverOnGlobalLayoutListenerC0031x f = new ViewTreeObserverOnGlobalLayoutListenerC0031x();

    public static K a(View view) {
        if (f401a == null) {
            f401a = new WeakHashMap();
        }
        K k2 = (K) f401a.get(view);
        if (k2 != null) {
            return k2;
        }
        K k3 = new K(view);
        f401a.put(view, k3);
        return k3;
    }

    public static boolean b(View view, KeyEvent keyEvent) {
        if (Build.VERSION.SDK_INT >= 28) {
            return false;
        }
        ArrayList arrayList = I.f398d;
        I i2 = (I) view.getTag(R.id.tag_unhandled_key_event_manager);
        if (i2 == null) {
            i2 = new I();
            i2.f399a = null;
            i2.b = null;
            i2.f400c = null;
            view.setTag(R.id.tag_unhandled_key_event_manager, i2);
        }
        if (keyEvent.getAction() == 0) {
            WeakHashMap weakHashMap = i2.f399a;
            if (weakHashMap != null) {
                weakHashMap.clear();
            }
            ArrayList arrayList2 = I.f398d;
            if (!arrayList2.isEmpty()) {
                synchronized (arrayList2) {
                    try {
                        if (i2.f399a == null) {
                            i2.f399a = new WeakHashMap();
                        }
                        for (int size = arrayList2.size() - 1; size >= 0; size--) {
                            ArrayList arrayList3 = I.f398d;
                            View view2 = (View) ((WeakReference) arrayList3.get(size)).get();
                            if (view2 == null) {
                                arrayList3.remove(size);
                            } else {
                                i2.f399a.put(view2, Boolean.TRUE);
                                for (ViewParent parent = view2.getParent(); parent instanceof View; parent = parent.getParent()) {
                                    i2.f399a.put((View) parent, Boolean.TRUE);
                                }
                            }
                        }
                    } catch (Throwable th) {
                        throw th;
                    }
                }
            }
        }
        View viewA = i2.a(view);
        if (keyEvent.getAction() == 0) {
            int keyCode = keyEvent.getKeyCode();
            if (viewA != null && !KeyEvent.isModifierKey(keyCode)) {
                if (i2.b == null) {
                    i2.b = new SparseArray();
                }
                i2.b.put(keyCode, new WeakReference(viewA));
            }
        }
        return viewA != null;
    }

    public static View.AccessibilityDelegate c(View view) {
        if (Build.VERSION.SDK_INT >= 29) {
            return F.a(view);
        }
        if (f402c) {
            return null;
        }
        if (b == null) {
            try {
                Field declaredField = View.class.getDeclaredField("mAccessibilityDelegate");
                b = declaredField;
                declaredField.setAccessible(true);
            } catch (Throwable unused) {
                f402c = true;
                return null;
            }
        }
        try {
            Object obj = b.get(view);
            if (obj instanceof View.AccessibilityDelegate) {
                return (View.AccessibilityDelegate) obj;
            }
            return null;
        } catch (Throwable unused2) {
            f402c = true;
            return null;
        }
    }

    public static CharSequence d(View view) {
        Object tag;
        if (Build.VERSION.SDK_INT >= 28) {
            tag = E.a(view);
        } else {
            tag = view.getTag(R.id.tag_accessibility_pane_title);
            if (!CharSequence.class.isInstance(tag)) {
                tag = null;
            }
        }
        return (CharSequence) tag;
    }

    public static ArrayList e(View view) {
        ArrayList arrayList = (ArrayList) view.getTag(R.id.tag_accessibility_actions);
        if (arrayList != null) {
            return arrayList;
        }
        ArrayList arrayList2 = new ArrayList();
        view.setTag(R.id.tag_accessibility_actions, arrayList2);
        return arrayList2;
    }

    public static String[] f(C0155w c0155w) {
        return Build.VERSION.SDK_INT >= 31 ? H.a(c0155w) : (String[]) c0155w.getTag(R.id.tag_on_receive_content_mime_types);
    }

    public static void g(View view, int i2) {
        AccessibilityManager accessibilityManager = (AccessibilityManager) view.getContext().getSystemService("accessibility");
        if (accessibilityManager.isEnabled()) {
            boolean z2 = d(view) != null && view.isShown() && view.getWindowVisibility() == 0;
            if (view.getAccessibilityLiveRegion() != 0 || z2) {
                AccessibilityEvent accessibilityEventObtain = AccessibilityEvent.obtain();
                accessibilityEventObtain.setEventType(z2 ? 32 : 2048);
                accessibilityEventObtain.setContentChangeTypes(i2);
                if (z2) {
                    accessibilityEventObtain.getText().add(d(view));
                    if (view.getImportantForAccessibility() == 0) {
                        view.setImportantForAccessibility(1);
                    }
                }
                view.sendAccessibilityEventUnchecked(accessibilityEventObtain);
                return;
            }
            if (i2 != 32) {
                if (view.getParent() != null) {
                    try {
                        view.getParent().notifySubtreeAccessibilityStateChanged(view, view, i2);
                        return;
                    } catch (AbstractMethodError e2) {
                        Log.e("ViewCompat", view.getParent().getClass().getSimpleName().concat(" does not fully implement ViewParent"), e2);
                        return;
                    }
                }
                return;
            }
            AccessibilityEvent accessibilityEventObtain2 = AccessibilityEvent.obtain();
            view.onInitializeAccessibilityEvent(accessibilityEventObtain2);
            accessibilityEventObtain2.setEventType(32);
            accessibilityEventObtain2.setContentChangeTypes(i2);
            accessibilityEventObtain2.setSource(view);
            view.onPopulateAccessibilityEvent(accessibilityEventObtain2);
            accessibilityEventObtain2.getText().add(d(view));
            accessibilityManager.sendAccessibilityEvent(accessibilityEventObtain2);
        }
    }

    /* JADX WARN: Multi-variable type inference failed */
    public static C0014f h(View view, C0014f c0014f) {
        if (Log.isLoggable("ViewCompat", 3)) {
            Log.d("ViewCompat", "performReceiveContent: " + c0014f + ", view=" + view.getClass().getSimpleName() + "[" + view.getId() + "]");
        }
        if (Build.VERSION.SDK_INT >= 31) {
            return H.b(view, c0014f);
        }
        N.k kVar = (N.k) view.getTag(R.id.tag_on_receive_content_listener);
        InterfaceC0024p interfaceC0024p = f404e;
        if (kVar == null) {
            if (view instanceof InterfaceC0024p) {
                interfaceC0024p = (InterfaceC0024p) view;
            }
            return interfaceC0024p.a(c0014f);
        }
        C0014f c0014fA = N.k.a(view, c0014f);
        if (c0014fA == null) {
            return null;
        }
        if (view instanceof InterfaceC0024p) {
            interfaceC0024p = (InterfaceC0024p) view;
        }
        return interfaceC0024p.a(c0014fA);
    }

    public static void i(View view, int i2) {
        ArrayList arrayListE = e(view);
        for (int i3 = 0; i3 < arrayListE.size(); i3++) {
            if (((L.e) arrayListE.get(i3)).a() == i2) {
                arrayListE.remove(i3);
                return;
            }
        }
    }

    public static void j(View view, L.e eVar, L.p pVar) {
        C0010b c0010b;
        L.e eVar2 = new L.e(null, eVar.b, null, pVar, eVar.f491c);
        View.AccessibilityDelegate accessibilityDelegateC = c(view);
        if (accessibilityDelegateC == null) {
            c0010b = null;
        } else {
            c0010b = accessibilityDelegateC instanceof C0009a ? ((C0009a) accessibilityDelegateC).f428a : new C0010b(accessibilityDelegateC);
        }
        if (c0010b == null) {
            c0010b = new C0010b();
        }
        l(view, c0010b);
        i(view, eVar2.a());
        e(view).add(eVar2);
        g(view, 0);
    }

    public static void k(View view, Context context, int[] iArr, AttributeSet attributeSet, TypedArray typedArray, int i2) {
        if (Build.VERSION.SDK_INT >= 29) {
            F.b(view, context, iArr, attributeSet, typedArray, i2, 0);
        }
    }

    public static void l(View view, C0010b c0010b) {
        if (c0010b == null && (c(view) instanceof C0009a)) {
            c0010b = new C0010b();
        }
        if (view.getImportantForAccessibility() == 0) {
            view.setImportantForAccessibility(1);
        }
        view.setAccessibilityDelegate(c0010b == null ? null : c0010b.b);
    }

    public static void m(View view, CharSequence charSequence) {
        new C0030w(R.id.tag_accessibility_pane_title, CharSequence.class, 8, 28, 1).d(view, charSequence);
        ViewTreeObserverOnGlobalLayoutListenerC0031x viewTreeObserverOnGlobalLayoutListenerC0031x = f;
        if (charSequence == null) {
            viewTreeObserverOnGlobalLayoutListenerC0031x.f476a.remove(view);
            view.removeOnAttachStateChangeListener(viewTreeObserverOnGlobalLayoutListenerC0031x);
            view.getViewTreeObserver().removeOnGlobalLayoutListener(viewTreeObserverOnGlobalLayoutListenerC0031x);
        } else {
            viewTreeObserverOnGlobalLayoutListenerC0031x.f476a.put(view, Boolean.valueOf(view.isShown() && view.getWindowVisibility() == 0));
            view.addOnAttachStateChangeListener(viewTreeObserverOnGlobalLayoutListenerC0031x);
            if (view.isAttachedToWindow()) {
                view.getViewTreeObserver().addOnGlobalLayoutListener(viewTreeObserverOnGlobalLayoutListenerC0031x);
            }
        }
    }
}
