package androidx.fragment.app;

import K.AbstractC0033z;
import K.h0;
import android.animation.LayoutTransition;
import android.content.Context;
import android.content.ContextWrapper;
import android.content.res.TypedArray;
import android.graphics.Canvas;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowInsets;
import android.widget.FrameLayout;
import com.fortid.cryptowallet.R;
import java.lang.reflect.Modifier;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.Iterator;
import java.util.WeakHashMap;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final class FragmentContainerView extends FrameLayout {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ArrayList f1234a;
    public final ArrayList b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public View.OnApplyWindowInsetsListener f1235c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1236d;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public FragmentContainerView(Context context, AttributeSet attributeSet) {
        String str;
        super(context, attributeSet, 0);
        T0.c.e(context, "context");
        this.f1234a = new ArrayList();
        this.b = new ArrayList();
        this.f1236d = true;
        if (attributeSet != null) {
            String classAttribute = attributeSet.getClassAttribute();
            TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, S.a.b, 0, 0);
            if (classAttribute == null) {
                classAttribute = typedArrayObtainStyledAttributes.getString(0);
                str = "android:name";
            } else {
                str = "class";
            }
            typedArrayObtainStyledAttributes.recycle();
            if (classAttribute == null || isInEditMode()) {
                return;
            }
            throw new UnsupportedOperationException("FragmentContainerView must be within a FragmentActivity to use " + str + "=\"" + classAttribute + '\"');
        }
    }

    public final void a(View view) {
        if (this.b.contains(view)) {
            this.f1234a.add(view);
        }
    }

    @Override // android.view.ViewGroup
    public final void addView(View view, int i2, ViewGroup.LayoutParams layoutParams) {
        T0.c.e(view, "child");
        Object tag = view.getTag(R.id.fragment_container_view_tag);
        if ((tag instanceof AbstractComponentCallbacksC0075q ? (AbstractComponentCallbacksC0075q) tag : null) != null) {
            super.addView(view, i2, layoutParams);
            return;
        }
        throw new IllegalStateException(("Views added to a FragmentContainerView must be associated with a Fragment. View " + view + " is not associated with a Fragment.").toString());
    }

    @Override // android.view.ViewGroup, android.view.View
    public final WindowInsets dispatchApplyWindowInsets(WindowInsets windowInsets) {
        h0 h0VarG;
        T0.c.e(windowInsets, "insets");
        h0 h0VarG2 = h0.g(null, windowInsets);
        View.OnApplyWindowInsetsListener onApplyWindowInsetsListener = this.f1235c;
        if (onApplyWindowInsetsListener != null) {
            WindowInsets windowInsetsOnApplyWindowInsets = onApplyWindowInsetsListener.onApplyWindowInsets(this, windowInsets);
            T0.c.d(windowInsetsOnApplyWindowInsets, "onApplyWindowInsetsListe…lyWindowInsets(v, insets)");
            h0VarG = h0.g(null, windowInsetsOnApplyWindowInsets);
        } else {
            WeakHashMap weakHashMap = K.J.f401a;
            WindowInsets windowInsetsF = h0VarG2.f();
            if (windowInsetsF != null) {
                WindowInsets windowInsetsB = AbstractC0033z.b(this, windowInsetsF);
                if (!windowInsetsB.equals(windowInsetsF)) {
                    h0VarG2 = h0.g(this, windowInsetsB);
                }
            }
            h0VarG = h0VarG2;
        }
        if (!h0VarG.f456a.m()) {
            int childCount = getChildCount();
            for (int i2 = 0; i2 < childCount; i2++) {
                View childAt = getChildAt(i2);
                WeakHashMap weakHashMap2 = K.J.f401a;
                WindowInsets windowInsetsF2 = h0VarG.f();
                if (windowInsetsF2 != null) {
                    WindowInsets windowInsetsA = AbstractC0033z.a(childAt, windowInsetsF2);
                    if (!windowInsetsA.equals(windowInsetsF2)) {
                        h0.g(childAt, windowInsetsA);
                    }
                }
            }
        }
        return windowInsets;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void dispatchDraw(Canvas canvas) {
        T0.c.e(canvas, "canvas");
        if (this.f1236d) {
            Iterator it = this.f1234a.iterator();
            while (it.hasNext()) {
                super.drawChild(canvas, (View) it.next(), getDrawingTime());
            }
        }
        super.dispatchDraw(canvas);
    }

    @Override // android.view.ViewGroup
    public final boolean drawChild(Canvas canvas, View view, long j2) {
        T0.c.e(canvas, "canvas");
        T0.c.e(view, "child");
        if (this.f1236d) {
            ArrayList arrayList = this.f1234a;
            if (!arrayList.isEmpty() && arrayList.contains(view)) {
                return false;
            }
        }
        return super.drawChild(canvas, view, j2);
    }

    @Override // android.view.ViewGroup
    public final void endViewTransition(View view) {
        T0.c.e(view, "view");
        this.b.remove(view);
        if (this.f1234a.remove(view)) {
            this.f1236d = true;
        }
        super.endViewTransition(view);
    }

    public final <F extends AbstractComponentCallbacksC0075q> F getFragment() {
        AbstractActivityC0104h abstractActivityC0104h;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q;
        G g;
        View view = this;
        while (true) {
            abstractActivityC0104h = null;
            if (view == null) {
                abstractComponentCallbacksC0075q = null;
                break;
            }
            Object tag = view.getTag(R.id.fragment_container_view_tag);
            abstractComponentCallbacksC0075q = tag instanceof AbstractComponentCallbacksC0075q ? (AbstractComponentCallbacksC0075q) tag : null;
            if (abstractComponentCallbacksC0075q != null) {
                break;
            }
            Object parent = view.getParent();
            view = parent instanceof View ? (View) parent : null;
        }
        if (abstractComponentCallbacksC0075q == null) {
            for (Context context = getContext(); context instanceof ContextWrapper; context = ((ContextWrapper) context).getBaseContext()) {
                if (context instanceof AbstractActivityC0104h) {
                    abstractActivityC0104h = (AbstractActivityC0104h) context;
                    break;
                }
            }
            if (abstractActivityC0104h == null) {
                throw new IllegalStateException("View " + this + " is not within a subclass of FragmentActivity.");
            }
            g = ((C0076s) abstractActivityC0104h.f2152r.b).f1429j;
        } else {
            if (!abstractComponentCallbacksC0075q.m()) {
                throw new IllegalStateException("The Fragment " + abstractComponentCallbacksC0075q + " that owns View " + this + " has already been destroyed. Nested fragments should always use the child FragmentManager.");
            }
            g = abstractComponentCallbacksC0075q.g();
        }
        return (F) g.z(getId());
    }

    @Override // android.view.View
    public final WindowInsets onApplyWindowInsets(WindowInsets windowInsets) {
        T0.c.e(windowInsets, "insets");
        return windowInsets;
    }

    @Override // android.view.ViewGroup
    public final void removeAllViewsInLayout() {
        int childCount = getChildCount();
        while (true) {
            childCount--;
            if (-1 >= childCount) {
                super.removeAllViewsInLayout();
                return;
            } else {
                View childAt = getChildAt(childCount);
                T0.c.d(childAt, "view");
                a(childAt);
            }
        }
    }

    @Override // android.view.ViewGroup, android.view.ViewManager
    public final void removeView(View view) {
        T0.c.e(view, "view");
        a(view);
        super.removeView(view);
    }

    @Override // android.view.ViewGroup
    public final void removeViewAt(int i2) {
        View childAt = getChildAt(i2);
        T0.c.d(childAt, "view");
        a(childAt);
        super.removeViewAt(i2);
    }

    @Override // android.view.ViewGroup
    public final void removeViewInLayout(View view) {
        T0.c.e(view, "view");
        a(view);
        super.removeViewInLayout(view);
    }

    @Override // android.view.ViewGroup
    public final void removeViews(int i2, int i3) {
        int i4 = i2 + i3;
        for (int i5 = i2; i5 < i4; i5++) {
            View childAt = getChildAt(i5);
            T0.c.d(childAt, "view");
            a(childAt);
        }
        super.removeViews(i2, i3);
    }

    @Override // android.view.ViewGroup
    public final void removeViewsInLayout(int i2, int i3) {
        int i4 = i2 + i3;
        for (int i5 = i2; i5 < i4; i5++) {
            View childAt = getChildAt(i5);
            T0.c.d(childAt, "view");
            a(childAt);
        }
        super.removeViewsInLayout(i2, i3);
    }

    public final void setDrawDisappearingViewsLast(boolean z2) {
        this.f1236d = z2;
    }

    @Override // android.view.ViewGroup
    public void setLayoutTransition(LayoutTransition layoutTransition) {
        throw new UnsupportedOperationException("FragmentContainerView does not support Layout Transitions or animateLayoutChanges=\"true\".");
    }

    @Override // android.view.View
    public void setOnApplyWindowInsetsListener(View.OnApplyWindowInsetsListener onApplyWindowInsetsListener) {
        T0.c.e(onApplyWindowInsetsListener, "listener");
        this.f1235c = onApplyWindowInsetsListener;
    }

    @Override // android.view.ViewGroup
    public final void startViewTransition(View view) {
        T0.c.e(view, "view");
        if (view.getParent() == this) {
            this.b.add(view);
        }
        super.startViewTransition(view);
    }

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public FragmentContainerView(Context context, AttributeSet attributeSet, G g) {
        View view;
        super(context, attributeSet);
        T0.c.e(context, "context");
        T0.c.e(attributeSet, "attrs");
        T0.c.e(g, "fm");
        this.f1234a = new ArrayList();
        this.b = new ArrayList();
        this.f1236d = true;
        String classAttribute = attributeSet.getClassAttribute();
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, S.a.b, 0, 0);
        classAttribute = classAttribute == null ? typedArrayObtainStyledAttributes.getString(0) : classAttribute;
        String string = typedArrayObtainStyledAttributes.getString(1);
        typedArrayObtainStyledAttributes.recycle();
        int id = getId();
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qZ = g.z(id);
        if (classAttribute != null && abstractComponentCallbacksC0075qZ == null) {
            if (id == -1) {
                throw new IllegalStateException("FragmentContainerView must have an android:id to add Fragment " + classAttribute + (string != null ? " with tag ".concat(string) : ""));
            }
            A aB = g.B();
            context.getClassLoader();
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075qA = aB.a(classAttribute);
            T0.c.d(abstractComponentCallbacksC0075qA, "fm.fragmentFactory.insta…ontext.classLoader, name)");
            abstractComponentCallbacksC0075qA.f1388C = true;
            C0076s c0076s = abstractComponentCallbacksC0075qA.f1418s;
            if ((c0076s == null ? null : c0076s.g) != null) {
                abstractComponentCallbacksC0075qA.f1388C = true;
            }
            C0059a c0059a = new C0059a(g);
            c0059a.f1327o = true;
            abstractComponentCallbacksC0075qA.f1389D = this;
            int id2 = getId();
            String str = abstractComponentCallbacksC0075qA.f1395K;
            if (str != null) {
                T.d.c(abstractComponentCallbacksC0075qA, str);
            }
            Class<?> cls = abstractComponentCallbacksC0075qA.getClass();
            int modifiers = cls.getModifiers();
            if (!cls.isAnonymousClass() && Modifier.isPublic(modifiers) && (!cls.isMemberClass() || Modifier.isStatic(modifiers))) {
                if (string != null) {
                    String str2 = abstractComponentCallbacksC0075qA.f1423x;
                    if (str2 != null && !string.equals(str2)) {
                        throw new IllegalStateException("Can't change tag of fragment " + abstractComponentCallbacksC0075qA + ": was " + abstractComponentCallbacksC0075qA.f1423x + " now " + string);
                    }
                    abstractComponentCallbacksC0075qA.f1423x = string;
                }
                if (id2 != 0) {
                    if (id2 == -1) {
                        throw new IllegalArgumentException("Can't add fragment " + abstractComponentCallbacksC0075qA + " with tag " + string + " to container view with no id");
                    }
                    int i2 = abstractComponentCallbacksC0075qA.f1421v;
                    if (i2 != 0 && i2 != id2) {
                        throw new IllegalStateException("Can't change container ID of fragment " + abstractComponentCallbacksC0075qA + ": was " + abstractComponentCallbacksC0075qA.f1421v + " now " + id2);
                    }
                    abstractComponentCallbacksC0075qA.f1421v = id2;
                    abstractComponentCallbacksC0075qA.f1422w = id2;
                }
                c0059a.b(new M(1, abstractComponentCallbacksC0075qA));
                G g2 = c0059a.f1328p;
                abstractComponentCallbacksC0075qA.f1417r = g2;
                if (!c0059a.g) {
                    if (g2.f1265t != null && !g2.f1242G) {
                        g2.w(true);
                        c0059a.a(g2.f1244I, g2.f1245J);
                        g2.b = true;
                        try {
                            g2.O(g2.f1244I, g2.f1245J);
                            g2.d();
                            g2.Z();
                            if (g2.f1243H) {
                                g2.f1243H = false;
                                g2.X();
                            }
                            ((HashMap) g2.f1250c.b).values().removeAll(Collections.singleton(null));
                        } catch (Throwable th) {
                            g2.d();
                            throw th;
                        }
                    }
                } else {
                    throw new IllegalStateException("This transaction is already being added to the back stack");
                }
            } else {
                throw new IllegalStateException("Fragment " + cls.getCanonicalName() + " must be a public static class to be  properly recreated from instance state.");
            }
        }
        for (L l2 : g.f1250c.g()) {
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = l2.f1296c;
            if (abstractComponentCallbacksC0075q.f1422w == getId() && (view = abstractComponentCallbacksC0075q.f1390E) != null && view.getParent() == null) {
                abstractComponentCallbacksC0075q.f1389D = this;
                l2.b();
            }
        }
    }
}
