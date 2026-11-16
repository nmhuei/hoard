package K;

import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewParent;

/* JADX INFO: renamed from: K.k, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0019k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public ViewParent f463a;
    public ViewParent b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ViewGroup f464c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f465d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int[] f466e;

    public C0019k(ViewGroup viewGroup) {
        this.f464c = viewGroup;
    }

    public final boolean a(float f, float f2, boolean z2) {
        ViewParent viewParentE;
        if (!this.f465d || (viewParentE = e(0)) == null) {
            return false;
        }
        try {
            return viewParentE.onNestedFling(this.f464c, f, f2, z2);
        } catch (AbstractMethodError e2) {
            Log.e("ViewParentCompat", "ViewParent " + viewParentE + " does not implement interface method onNestedFling", e2);
            return false;
        }
    }

    public final boolean b(float f, float f2) {
        ViewParent viewParentE;
        if (!this.f465d || (viewParentE = e(0)) == null) {
            return false;
        }
        try {
            return viewParentE.onNestedPreFling(this.f464c, f, f2);
        } catch (AbstractMethodError e2) {
            Log.e("ViewParentCompat", "ViewParent " + viewParentE + " does not implement interface method onNestedPreFling", e2);
            return false;
        }
    }

    public final boolean c(int i2, int i3, int i4, int[] iArr, int[] iArr2) {
        ViewParent viewParentE;
        int i5;
        int i6;
        int[] iArr3;
        if (!this.f465d || (viewParentE = e(i4)) == null) {
            return false;
        }
        if (i2 == 0 && i3 == 0) {
            if (iArr2 == null) {
                return false;
            }
            iArr2[0] = 0;
            iArr2[1] = 0;
            return false;
        }
        ViewGroup viewGroup = this.f464c;
        if (iArr2 != null) {
            viewGroup.getLocationInWindow(iArr2);
            i5 = iArr2[0];
            i6 = iArr2[1];
        } else {
            i5 = 0;
            i6 = 0;
        }
        if (iArr == null) {
            if (this.f466e == null) {
                this.f466e = new int[2];
            }
            iArr3 = this.f466e;
        } else {
            iArr3 = iArr;
        }
        iArr3[0] = 0;
        iArr3[1] = 0;
        if (viewParentE instanceof InterfaceC0020l) {
            ((InterfaceC0020l) viewParentE).e(viewGroup, i2, i3, iArr3, i4);
        } else if (i4 == 0) {
            try {
                viewParentE.onNestedPreScroll(viewGroup, i2, i3, iArr3);
            } catch (AbstractMethodError e2) {
                Log.e("ViewParentCompat", "ViewParent " + viewParentE + " does not implement interface method onNestedPreScroll", e2);
            }
        }
        if (iArr2 != null) {
            viewGroup.getLocationInWindow(iArr2);
            iArr2[0] = iArr2[0] - i5;
            iArr2[1] = iArr2[1] - i6;
        }
        return (iArr3[0] == 0 && iArr3[1] == 0) ? false : true;
    }

    public final boolean d(int i2, int i3, int i4, int i5, int[] iArr, int i6, int[] iArr2) {
        ViewParent viewParentE;
        int i7;
        int i8;
        int[] iArr3;
        if (!this.f465d || (viewParentE = e(i6)) == null) {
            return false;
        }
        if (i2 == 0 && i3 == 0 && i4 == 0 && i5 == 0) {
            if (iArr != null) {
                iArr[0] = 0;
                iArr[1] = 0;
            }
            return false;
        }
        ViewGroup viewGroup = this.f464c;
        if (iArr != null) {
            viewGroup.getLocationInWindow(iArr);
            i7 = iArr[0];
            i8 = iArr[1];
        } else {
            i7 = 0;
            i8 = 0;
        }
        if (iArr2 == null) {
            if (this.f466e == null) {
                this.f466e = new int[2];
            }
            int[] iArr4 = this.f466e;
            iArr4[0] = 0;
            iArr4[1] = 0;
            iArr3 = iArr4;
        } else {
            iArr3 = iArr2;
        }
        if (viewParentE instanceof InterfaceC0021m) {
            ((InterfaceC0021m) viewParentE).b(viewGroup, i2, i3, i4, i5, i6, iArr3);
        } else {
            iArr3[0] = iArr3[0] + i4;
            iArr3[1] = iArr3[1] + i5;
            if (viewParentE instanceof InterfaceC0020l) {
                ((InterfaceC0020l) viewParentE).c(viewGroup, i2, i3, i4, i5, i6);
            } else if (i6 == 0) {
                try {
                    viewParentE.onNestedScroll(viewGroup, i2, i3, i4, i5);
                } catch (AbstractMethodError e2) {
                    Log.e("ViewParentCompat", "ViewParent " + viewParentE + " does not implement interface method onNestedScroll", e2);
                }
            }
        }
        if (iArr != null) {
            viewGroup.getLocationInWindow(iArr);
            iArr[0] = iArr[0] - i7;
            iArr[1] = iArr[1] - i8;
        }
        return true;
    }

    public final ViewParent e(int i2) {
        if (i2 == 0) {
            return this.f463a;
        }
        if (i2 != 1) {
            return null;
        }
        return this.b;
    }

    public final boolean f(int i2) {
        return e(i2) != null;
    }

    public final boolean g(int i2, int i3) {
        boolean zOnStartNestedScroll;
        if (f(i3)) {
            return true;
        }
        if (this.f465d) {
            View view = this.f464c;
            View view2 = view;
            for (ViewParent parent = view.getParent(); parent != null; parent = parent.getParent()) {
                boolean z2 = parent instanceof InterfaceC0020l;
                if (z2) {
                    zOnStartNestedScroll = ((InterfaceC0020l) parent).f(view2, view, i2, i3);
                } else if (i3 == 0) {
                    try {
                        zOnStartNestedScroll = parent.onStartNestedScroll(view2, view, i2);
                    } catch (AbstractMethodError e2) {
                        Log.e("ViewParentCompat", "ViewParent " + parent + " does not implement interface method onStartNestedScroll", e2);
                        zOnStartNestedScroll = false;
                    }
                } else {
                    zOnStartNestedScroll = false;
                }
                if (zOnStartNestedScroll) {
                    if (i3 == 0) {
                        this.f463a = parent;
                    } else if (i3 == 1) {
                        this.b = parent;
                    }
                    if (z2) {
                        ((InterfaceC0020l) parent).a(view2, view, i2, i3);
                    } else if (i3 == 0) {
                        try {
                            parent.onNestedScrollAccepted(view2, view, i2);
                        } catch (AbstractMethodError e3) {
                            Log.e("ViewParentCompat", "ViewParent " + parent + " does not implement interface method onNestedScrollAccepted", e3);
                        }
                    }
                    return true;
                }
                if (parent instanceof View) {
                    view2 = (View) parent;
                }
            }
        }
        return false;
    }

    public final void h(int i2) {
        ViewParent viewParentE = e(i2);
        if (viewParentE != null) {
            boolean z2 = viewParentE instanceof InterfaceC0020l;
            ViewGroup viewGroup = this.f464c;
            if (z2) {
                ((InterfaceC0020l) viewParentE).d(viewGroup, i2);
            } else if (i2 == 0) {
                try {
                    viewParentE.onStopNestedScroll(viewGroup);
                } catch (AbstractMethodError e2) {
                    Log.e("ViewParentCompat", "ViewParent " + viewParentE + " does not implement interface method onStopNestedScroll", e2);
                }
            }
            if (i2 == 0) {
                this.f463a = null;
            } else {
                if (i2 != 1) {
                    return;
                }
                this.b = null;
            }
        }
    }
}
