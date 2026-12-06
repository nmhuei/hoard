package P;

import C.g;
import K.C0010b;
import K.J;
import android.graphics.Rect;
import android.view.View;
import android.view.ViewParent;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityManager;
import android.view.accessibility.AccessibilityNodeInfo;
import com.google.android.material.chip.Chip;
import java.util.ArrayList;
import java.util.Collections;
import java.util.WeakHashMap;
import p023o.k;

/* JADX INFO: loaded from: classes.dex */
public abstract class b extends C0010b {

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public static final Rect f540n = new Rect(Integer.MAX_VALUE, Integer.MAX_VALUE, Integer.MIN_VALUE, Integer.MIN_VALUE);

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public static final F0.e f541o = new F0.e(4);

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public static final F0.e f542p = new F0.e(5);

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final AccessibilityManager f545h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final Chip f546i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public a f547j;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Rect f543d = new Rect();

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final Rect f544e = new Rect();
    public final Rect f = new Rect();
    public final int[] g = new int[2];

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f548k = Integer.MIN_VALUE;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f549l = Integer.MIN_VALUE;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f550m = Integer.MIN_VALUE;

    public b(Chip chip) {
        if (chip == null) {
            throw new IllegalArgumentException("View may not be null");
        }
        this.f546i = chip;
        this.f545h = (AccessibilityManager) chip.getContext().getSystemService("accessibility");
        chip.setFocusable(true);
        WeakHashMap weakHashMap = J.f401a;
        if (chip.getImportantForAccessibility() == 0) {
            chip.setImportantForAccessibility(1);
        }
    }

    @Override // K.C0010b
    public final g b(View view) {
        if (this.f547j == null) {
            this.f547j = new a(this);
        }
        return this.f547j;
    }

    @Override // K.C0010b
    public final void d(View view, L.g gVar) {
        View.AccessibilityDelegate accessibilityDelegate = this.f438a;
        AccessibilityNodeInfo accessibilityNodeInfo = gVar.f493a;
        accessibilityDelegate.onInitializeAccessibilityNodeInfo(view, accessibilityNodeInfo);
        Chip chip = ((p035u0.d) this).f3239q;
        accessibilityNodeInfo.setCheckable(chip.d());
        accessibilityNodeInfo.setClickable(chip.isClickable());
        accessibilityNodeInfo.setClassName(chip.getAccessibilityClassName());
        accessibilityNodeInfo.setText(chip.getText());
    }

    public final boolean j(int i2) {
        if (this.f549l != i2) {
            return false;
        }
        this.f549l = Integer.MIN_VALUE;
        p035u0.d dVar = (p035u0.d) this;
        if (i2 == 1) {
            Chip chip = dVar.f3239q;
            chip.f1746m = false;
            chip.refreshDrawableState();
        }
        q(i2, 8);
        return true;
    }

    public final L.g k(int i2) {
        AccessibilityNodeInfo accessibilityNodeInfoObtain = AccessibilityNodeInfo.obtain();
        L.g gVar = new L.g(accessibilityNodeInfoObtain);
        accessibilityNodeInfoObtain.setEnabled(true);
        accessibilityNodeInfoObtain.setFocusable(true);
        accessibilityNodeInfoObtain.setClassName("android.view.View");
        Rect rect = f540n;
        accessibilityNodeInfoObtain.setBoundsInParent(rect);
        accessibilityNodeInfoObtain.setBoundsInScreen(rect);
        Chip chip = this.f546i;
        accessibilityNodeInfoObtain.setParent(chip);
        o(i2, gVar);
        if (gVar.g() == null && accessibilityNodeInfoObtain.getContentDescription() == null) {
            throw new RuntimeException("Callbacks must add text or a content description in populateNodeForVirtualViewId()");
        }
        Rect rect2 = this.f544e;
        gVar.f(rect2);
        if (rect2.equals(rect)) {
            throw new RuntimeException("Callbacks must set parent bounds in populateNodeForVirtualViewId()");
        }
        int actions = accessibilityNodeInfoObtain.getActions();
        if ((actions & 64) != 0) {
            throw new RuntimeException("Callbacks must not add ACTION_ACCESSIBILITY_FOCUS in populateNodeForVirtualViewId()");
        }
        if ((actions & 128) != 0) {
            throw new RuntimeException("Callbacks must not add ACTION_CLEAR_ACCESSIBILITY_FOCUS in populateNodeForVirtualViewId()");
        }
        accessibilityNodeInfoObtain.setPackageName(chip.getContext().getPackageName());
        gVar.b = i2;
        accessibilityNodeInfoObtain.setSource(chip, i2);
        if (this.f548k == i2) {
            accessibilityNodeInfoObtain.setAccessibilityFocused(true);
            gVar.a(128);
        } else {
            accessibilityNodeInfoObtain.setAccessibilityFocused(false);
            gVar.a(64);
        }
        boolean z2 = this.f549l == i2;
        if (z2) {
            gVar.a(2);
        } else if (accessibilityNodeInfoObtain.isFocusable()) {
            gVar.a(1);
        }
        accessibilityNodeInfoObtain.setFocused(z2);
        int[] iArr = this.g;
        chip.getLocationOnScreen(iArr);
        Rect rect3 = this.f543d;
        accessibilityNodeInfoObtain.getBoundsInScreen(rect3);
        if (rect3.equals(rect)) {
            gVar.f(rect3);
            rect3.offset(iArr[0] - chip.getScrollX(), iArr[1] - chip.getScrollY());
        }
        Rect rect4 = this.f;
        if (chip.getLocalVisibleRect(rect4)) {
            rect4.offset(iArr[0] - chip.getScrollX(), iArr[1] - chip.getScrollY());
            if (rect3.intersect(rect4)) {
                accessibilityNodeInfoObtain.setBoundsInScreen(rect3);
                if (!rect3.isEmpty() && chip.getWindowVisibility() == 0) {
                    Object parent = chip.getParent();
                    while (parent instanceof View) {
                        View view = (View) parent;
                        if (view.getAlpha() > 0.0f && view.getVisibility() == 0) {
                            parent = view.getParent();
                        }
                    }
                    if (parent != null) {
                        accessibilityNodeInfoObtain.setVisibleToUser(true);
                    }
                }
            }
        }
        return gVar;
    }

    public abstract void l(ArrayList arrayList);

    /* JADX WARN: Code duplicated, block: B:114:0x0155 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:115:0x0155 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:116:0x0155 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:117:0x0155 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:40:0x00bf A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:41:0x00c1 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:42:0x00c3 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:43:0x00c5  */
    /* JADX WARN: Code duplicated, block: B:44:0x00d1  */
    /* JADX WARN: Code duplicated, block: B:46:0x00d7  */
    /* JADX WARN: Code duplicated, block: B:47:0x00e3  */
    /* JADX WARN: Code duplicated, block: B:48:0x00ee  */
    /* JADX WARN: Code duplicated, block: B:51:0x0107  */
    /* JADX WARN: Code duplicated, block: B:54:0x0110  */
    /* JADX WARN: Code duplicated, block: B:57:0x011d  */
    /* JADX WARN: Code duplicated, block: B:66:0x0132  */
    /* JADX WARN: Code duplicated, block: B:68:0x0150  */
    /* JADX WARN: Code duplicated, block: B:88:0x01a6  */
    public final boolean m(int i2, Rect rect) {
        int i3;
        int i4;
        Object obj;
        L.g gVar;
        int i5;
        Rect rect2;
        int i6;
        Rect rect3;
        int i7;
        L.g gVar2;
        int i8;
        int iB0;
        int iD0;
        ArrayList arrayList = new ArrayList();
        l(arrayList);
        k kVar = new k();
        for (int i9 = 0; i9 < arrayList.size(); i9++) {
            kVar.c(((Integer) arrayList.get(i9)).intValue(), k(((Integer) arrayList.get(i9)).intValue()));
        }
        int i10 = this.f549l;
        int i11 = Integer.MIN_VALUE;
        L.g gVar3 = i10 == Integer.MIN_VALUE ? null : (L.g) kVar.b(i10);
        F0.e eVar = f541o;
        F0.e eVar2 = f542p;
        Chip chip = this.f546i;
        if (i2 == 1 || i2 == 2) {
            i3 = 0;
            i4 = -1;
            WeakHashMap weakHashMap = J.f401a;
            boolean z2 = chip.getLayoutDirection() == 1;
            eVar2.getClass();
            int i12 = kVar.f2920c;
            ArrayList arrayList2 = new ArrayList(i12);
            for (int i13 = 0; i13 < i12; i13++) {
                arrayList2.add((L.g) kVar.b[i13]);
            }
            Collections.sort(arrayList2, new c(z2, eVar));
            if (i2 == 1) {
                int size = arrayList2.size();
                if (gVar3 != null) {
                    size = arrayList2.indexOf(gVar3);
                }
                int i14 = size - 1;
                if (i14 >= 0) {
                    obj = arrayList2.get(i14);
                } else {
                    obj = null;
                }
            } else {
                if (i2 != 2) {
                    throw new IllegalArgumentException("direction must be one of {FOCUS_FORWARD, FOCUS_BACKWARD}.");
                }
                int size2 = arrayList2.size();
                int iLastIndexOf = (gVar3 == null ? -1 : arrayList2.lastIndexOf(gVar3)) + 1;
                if (iLastIndexOf < size2) {
                    obj = arrayList2.get(iLastIndexOf);
                } else {
                    obj = null;
                }
            }
            gVar = (L.g) obj;
        } else {
            if (i2 != 17 && i2 != 33 && i2 != 66 && i2 != 130) {
                throw new IllegalArgumentException("direction must be one of {FOCUS_FORWARD, FOCUS_BACKWARD, FOCUS_UP, FOCUS_DOWN, FOCUS_LEFT, FOCUS_RIGHT}.");
            }
            Rect rect4 = new Rect();
            int i15 = this.f549l;
            if (i15 != Integer.MIN_VALUE) {
                n(i15).f(rect4);
            } else {
                if (rect != null) {
                    rect4.set(rect);
                } else {
                    int width = chip.getWidth();
                    int height = chip.getHeight();
                    if (i2 == 17) {
                        i4 = -1;
                        rect4.set(width, 0, width, height);
                    } else if (i2 == 33) {
                        i4 = -1;
                        rect4.set(0, height, width, height);
                    } else if (i2 == 66) {
                        rect4.set(-1, 0, -1, height);
                        i4 = -1;
                    } else {
                        if (i2 != 130) {
                            throw new IllegalArgumentException("direction must be one of {FOCUS_UP, FOCUS_DOWN, FOCUS_LEFT, FOCUS_RIGHT}.");
                        }
                        rect4.set(0, -1, width, -1);
                        i4 = -1;
                    }
                }
                rect2 = new Rect(rect4);
                if (i2 != 17) {
                    i3 = 0;
                    rect2.offset(rect4.width() + 1, 0);
                } else if (i2 != 33) {
                    i3 = 0;
                    rect2.offset(0, rect4.height() + 1);
                } else if (i2 != 66) {
                    i3 = 0;
                    rect2.offset(-(rect4.width() + 1), 0);
                } else {
                    if (i2 == 130) {
                        throw new IllegalArgumentException("direction must be one of {FOCUS_UP, FOCUS_DOWN, FOCUS_LEFT, FOCUS_RIGHT}.");
                    }
                    i3 = 0;
                    rect2.offset(0, -(rect4.height() + 1));
                }
                eVar2.getClass();
                i6 = kVar.f2920c;
                rect3 = new Rect();
                gVar = null;
                for (i7 = i3; i7 < i6; i7++) {
                    gVar2 = (L.g) kVar.b[i7];
                    if (gVar2 == gVar3) {
                        eVar.getClass();
                        gVar2.f(rect3);
                        if (A.a.U(i2, rect4, rect3)) {
                            if (A.a.U(i2, rect4, rect2) || A.a.e(i2, rect4, rect3, rect2)) {
                                rect2.set(rect3);
                                gVar = gVar2;
                            } else if (A.a.e(i2, rect4, rect2, rect3)) {
                                int iB1 = A.a.b0(i2, rect4, rect3);
                                int iD1 = A.a.d0(i2, rect4, rect3);
                                i8 = (iD1 * iD1) + (iB1 * 13 * iB1);
                                iB0 = A.a.b0(i2, rect4, rect2);
                                iD0 = A.a.d0(i2, rect4, rect2);
                                if (i8 < (iD0 * iD0) + (iB0 * 13 * iB0)) {
                                    rect2.set(rect3);
                                    gVar = gVar2;
                                }
                            }
                        }
                    }
                }
            }
            i4 = -1;
            rect2 = new Rect(rect4);
            if (i2 != 17) {
                i3 = 0;
                rect2.offset(rect4.width() + 1, 0);
            } else if (i2 != 33) {
                i3 = 0;
                rect2.offset(0, rect4.height() + 1);
            } else if (i2 != 66) {
                i3 = 0;
                rect2.offset(-(rect4.width() + 1), 0);
            } else {
                if (i2 == 130) {
                    throw new IllegalArgumentException("direction must be one of {FOCUS_UP, FOCUS_DOWN, FOCUS_LEFT, FOCUS_RIGHT}.");
                }
                i3 = 0;
                rect2.offset(0, -(rect4.height() + 1));
            }
            eVar2.getClass();
            i6 = kVar.f2920c;
            rect3 = new Rect();
            gVar = null;
            while (i7 < i6) {
                gVar2 = (L.g) kVar.b[i7];
                if (gVar2 == gVar3) {
                    eVar.getClass();
                    gVar2.f(rect3);
                    if (A.a.U(i2, rect4, rect3)) {
                        if (A.a.U(i2, rect4, rect2)) {
                            rect2.set(rect3);
                            gVar = gVar2;
                        } else if (A.a.e(i2, rect4, rect2, rect3)) {
                            int iB2 = A.a.b0(i2, rect4, rect3);
                            int iD2 = A.a.d0(i2, rect4, rect3);
                            i8 = (iD2 * iD2) + (iB2 * 13 * iB2);
                            iB0 = A.a.b0(i2, rect4, rect2);
                            iD0 = A.a.d0(i2, rect4, rect2);
                            if (i8 < (iD0 * iD0) + (iB0 * 13 * iB0)) {
                                rect2.set(rect3);
                                gVar = gVar2;
                            }
                        }
                    }
                }
            }
        }
        L.g gVar4 = gVar;
        if (gVar4 != null) {
            int i16 = kVar.f2920c;
            int i17 = i3;
            while (true) {
                if (i17 >= i16) {
                    i5 = i4;
                    break;
                }
                if (kVar.b[i17] == gVar4) {
                    i5 = i17;
                    break;
                }
                i17++;
            }
            i11 = kVar.f2919a[i5];
        }
        return p(i11);
    }

    public final L.g n(int i2) {
        if (i2 != -1) {
            return k(i2);
        }
        Chip chip = this.f546i;
        AccessibilityNodeInfo accessibilityNodeInfoObtain = AccessibilityNodeInfo.obtain(chip);
        L.g gVar = new L.g(accessibilityNodeInfoObtain);
        WeakHashMap weakHashMap = J.f401a;
        chip.onInitializeAccessibilityNodeInfo(accessibilityNodeInfoObtain);
        ArrayList arrayList = new ArrayList();
        l(arrayList);
        if (accessibilityNodeInfoObtain.getChildCount() > 0 && arrayList.size() > 0) {
            throw new RuntimeException("Views cannot have both real and virtual children");
        }
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            gVar.f493a.addChild(chip, ((Integer) arrayList.get(i3)).intValue());
        }
        return gVar;
    }

    public abstract void o(int i2, L.g gVar);

    public final boolean p(int i2) {
        int i3;
        Chip chip = this.f546i;
        if ((!chip.isFocused() && !chip.requestFocus()) || (i3 = this.f549l) == i2) {
            return false;
        }
        if (i3 != Integer.MIN_VALUE) {
            j(i3);
        }
        if (i2 == Integer.MIN_VALUE) {
            return false;
        }
        this.f549l = i2;
        p035u0.d dVar = (p035u0.d) this;
        if (i2 == 1) {
            Chip chip2 = dVar.f3239q;
            chip2.f1746m = true;
            chip2.refreshDrawableState();
        }
        q(i2, 8);
        return true;
    }

    public final void q(int i2, int i3) {
        View view;
        ViewParent parent;
        AccessibilityEvent accessibilityEventObtain;
        if (i2 == Integer.MIN_VALUE || !this.f545h.isEnabled() || (parent = (view = this.f546i).getParent()) == null) {
            return;
        }
        if (i2 != -1) {
            accessibilityEventObtain = AccessibilityEvent.obtain(i3);
            L.g gVarN = n(i2);
            accessibilityEventObtain.getText().add(gVarN.g());
            AccessibilityNodeInfo accessibilityNodeInfo = gVarN.f493a;
            accessibilityEventObtain.setContentDescription(accessibilityNodeInfo.getContentDescription());
            accessibilityEventObtain.setScrollable(accessibilityNodeInfo.isScrollable());
            accessibilityEventObtain.setPassword(accessibilityNodeInfo.isPassword());
            accessibilityEventObtain.setEnabled(accessibilityNodeInfo.isEnabled());
            accessibilityEventObtain.setChecked(accessibilityNodeInfo.isChecked());
            if (accessibilityEventObtain.getText().isEmpty() && accessibilityEventObtain.getContentDescription() == null) {
                throw new RuntimeException("Callbacks must add text or a content description in populateEventForVirtualViewId()");
            }
            accessibilityEventObtain.setClassName(accessibilityNodeInfo.getClassName());
            accessibilityEventObtain.setSource(view, i2);
            accessibilityEventObtain.setPackageName(view.getContext().getPackageName());
        } else {
            accessibilityEventObtain = AccessibilityEvent.obtain(i3);
            view.onInitializeAccessibilityEvent(accessibilityEventObtain);
        }
        parent.requestSendAccessibilityEvent(view, accessibilityEventObtain);
    }
}
