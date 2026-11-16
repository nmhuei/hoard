package K;

import Z.C0036c;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.Typeface;
import android.graphics.drawable.Drawable;
import android.location.LocationManager;
import android.text.Editable;
import android.text.Selection;
import android.text.TextPaint;
import android.util.AttributeSet;
import android.util.SparseArray;
import android.util.TypedValue;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewGroup;
import androidx.recyclerview.widget.RecyclerView;
import java.nio.ByteBuffer;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.Set;
import java.util.WeakHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import p013j.C0151u;

/* JADX INFO: renamed from: K.j, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0018j {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static C0018j f458e;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f459a;
    public final Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Object f460c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Object f461d;

    public C0018j(Z.C c2) {
        this.f459a = 1;
        this.b = c2;
        this.f460c = new C0036c();
        this.f461d = new ArrayList();
    }

    public static boolean c(Editable editable, KeyEvent keyEvent, boolean z2) {
        androidx.emoji2.text.v[] vVarArr;
        if (!KeyEvent.metaStateHasNoModifiers(keyEvent.getMetaState())) {
            return false;
        }
        int selectionStart = Selection.getSelectionStart(editable);
        int selectionEnd = Selection.getSelectionEnd(editable);
        if (selectionStart != -1 && selectionEnd != -1 && selectionStart == selectionEnd && (vVarArr = (androidx.emoji2.text.v[]) editable.getSpans(selectionStart, selectionEnd, androidx.emoji2.text.v.class)) != null && vVarArr.length > 0) {
            for (androidx.emoji2.text.v vVar : vVarArr) {
                int spanStart = editable.getSpanStart(vVar);
                int spanEnd = editable.getSpanEnd(vVar);
                if ((z2 && spanStart == selectionStart) || ((!z2 && spanEnd == selectionStart) || (selectionStart > spanStart && selectionStart < spanEnd))) {
                    editable.delete(spanStart, spanEnd);
                    return true;
                }
            }
        }
        return false;
    }

    public static C0018j q(Context context, AttributeSet attributeSet, int[] iArr, int i2) {
        return new C0018j(context, context.obtainStyledAttributes(attributeSet, iArr, i2, 0));
    }

    public void a(View view, int i2, boolean z2) {
        RecyclerView recyclerView = ((Z.C) this.b).f649a;
        int childCount = i2 < 0 ? recyclerView.getChildCount() : k(i2);
        ((C0036c) this.f460c).e(childCount, z2);
        if (z2) {
            o(view);
        }
        recyclerView.addView(view, childCount);
        RecyclerView.I(view);
    }

    public void b(View view, int i2, ViewGroup.LayoutParams layoutParams, boolean z2) {
        RecyclerView recyclerView = ((Z.C) this.b).f649a;
        int childCount = i2 < 0 ? recyclerView.getChildCount() : k(i2);
        ((C0036c) this.f460c).e(childCount, z2);
        if (z2) {
            o(view);
        }
        Z.a0 a0VarI = RecyclerView.I(view);
        if (a0VarI != null) {
            if (!a0VarI.k() && !a0VarI.p()) {
                throw new IllegalArgumentException("Called attach on a child which is not detached: " + a0VarI + recyclerView.y());
            }
            a0VarI.f712j &= -257;
        }
        recyclerView.attachViewToParent(view, childCount, layoutParams);
    }

    public void d(int i2) {
        Z.a0 a0VarI;
        int iK = k(i2);
        ((C0036c) this.f460c).f(iK);
        RecyclerView recyclerView = ((Z.C) this.b).f649a;
        View childAt = recyclerView.getChildAt(iK);
        if (childAt != null && (a0VarI = RecyclerView.I(childAt)) != null) {
            if (a0VarI.k() && !a0VarI.p()) {
                throw new IllegalArgumentException("called detach on an already detached child " + a0VarI + recyclerView.y());
            }
            a0VarI.a(256);
        }
        recyclerView.detachViewFromParent(iK);
    }

    public View e(int i2) {
        return ((Z.C) this.b).f649a.getChildAt(k(i2));
    }

    public int f() {
        return ((Z.C) this.b).f649a.getChildCount() - ((ArrayList) this.f461d).size();
    }

    public ColorStateList g(int i2) {
        int resourceId;
        ColorStateList colorStateListD;
        TypedArray typedArray = (TypedArray) this.f460c;
        return (!typedArray.hasValue(i2) || (resourceId = typedArray.getResourceId(i2, 0)) == 0 || (colorStateListD = A.a.D((Context) this.b, resourceId)) == null) ? typedArray.getColorStateList(i2) : colorStateListD;
    }

    public Drawable h(int i2) {
        int resourceId;
        TypedArray typedArray = (TypedArray) this.f460c;
        return (!typedArray.hasValue(i2) || (resourceId = typedArray.getResourceId(i2, 0)) == 0) ? typedArray.getDrawable(i2) : P.e.s((Context) this.b, resourceId);
    }

    public Drawable i(int i2) {
        int resourceId;
        Drawable drawableD;
        if (!((TypedArray) this.f460c).hasValue(i2) || (resourceId = ((TypedArray) this.f460c).getResourceId(i2, 0)) == 0) {
            return null;
        }
        C0151u c0151uA = C0151u.a();
        Context context = (Context) this.b;
        synchronized (c0151uA) {
            drawableD = c0151uA.f2794a.d(context, resourceId, true);
        }
        return drawableD;
    }

    public Typeface j(int i2, int i3, p013j.T t2) {
        int resourceId = ((TypedArray) this.f460c).getResourceId(i2, 0);
        if (resourceId == 0) {
            return null;
        }
        if (((TypedValue) this.f461d) == null) {
            this.f461d = new TypedValue();
        }
        TypedValue typedValue = (TypedValue) this.f461d;
        ThreadLocal threadLocal = B.o.f32a;
        Context context = (Context) this.b;
        if (context.isRestricted()) {
            return null;
        }
        return B.o.b(context, resourceId, typedValue, i3, t2, true, false);
    }

    public int k(int i2) {
        if (i2 < 0) {
            return -1;
        }
        int childCount = ((Z.C) this.b).f649a.getChildCount();
        int i3 = i2;
        while (i3 < childCount) {
            C0036c c0036c = (C0036c) this.f460c;
            int iB = i2 - (i3 - c0036c.b(i3));
            if (iB == 0) {
                while (c0036c.d(i3)) {
                    i3++;
                }
                return i3;
            }
            i3 += iB;
        }
        return -1;
    }

    public View l(int i2) {
        return ((Z.C) this.b).f649a.getChildAt(i2);
    }

    public int m() {
        return ((Z.C) this.b).f649a.getChildCount();
    }

    public boolean n(CharSequence charSequence, int i2, int i3, androidx.emoji2.text.u uVar) {
        if ((uVar.f1223c & 3) == 0) {
            androidx.emoji2.text.d dVar = (androidx.emoji2.text.d) this.f461d;
            Q.a aVarC = uVar.c();
            int iA = aVarC.a(8);
            if (iA != 0) {
                ((ByteBuffer) aVarC.f479d).getShort(iA + aVarC.f477a);
            }
            dVar.getClass();
            ThreadLocal threadLocal = androidx.emoji2.text.d.b;
            if (threadLocal.get() == null) {
                threadLocal.set(new StringBuilder());
            }
            StringBuilder sb = (StringBuilder) threadLocal.get();
            sb.setLength(0);
            while (i2 < i3) {
                sb.append(charSequence.charAt(i2));
                i2++;
            }
            TextPaint textPaint = dVar.f1194a;
            String string = sb.toString();
            int i4 = C.e.f48a;
            boolean zHasGlyph = textPaint.hasGlyph(string);
            int i5 = uVar.f1223c & 4;
            uVar.f1223c = zHasGlyph ? i5 | 2 : i5 | 1;
        }
        return (uVar.f1223c & 3) == 2;
    }

    public void o(View view) {
        ((ArrayList) this.f461d).add(view);
        Z.C c2 = (Z.C) this.b;
        Z.a0 a0VarI = RecyclerView.I(view);
        if (a0VarI != null) {
            int i2 = a0VarI.f719q;
            View view2 = a0VarI.f706a;
            if (i2 != -1) {
                a0VarI.f718p = i2;
            } else {
                WeakHashMap weakHashMap = J.f401a;
                a0VarI.f718p = view2.getImportantForAccessibility();
            }
            RecyclerView recyclerView = c2.f649a;
            if (recyclerView.L()) {
                a0VarI.f719q = 4;
                recyclerView.f1567p0.add(a0VarI);
            } else {
                WeakHashMap weakHashMap2 = J.f401a;
                view2.setImportantForAccessibility(4);
            }
        }
    }

    public boolean p(p036v.f fVar, p032t.d dVar, boolean z2) {
        int[] iArr = dVar.f3087c0;
        int i2 = iArr[0];
        p034u.b bVar = (p034u.b) this.f460c;
        bVar.f3201a = i2;
        bVar.b = iArr[1];
        bVar.f3202c = dVar.l();
        bVar.f3203d = dVar.i();
        bVar.f3206i = false;
        bVar.f3207j = z2;
        boolean z3 = bVar.f3201a == 3;
        boolean z4 = bVar.b == 3;
        boolean z5 = z3 && dVar.f3068L > 0.0f;
        boolean z6 = z4 && dVar.f3068L > 0.0f;
        int[] iArr2 = dVar.f3094l;
        if (z5 && iArr2[0] == 4) {
            bVar.f3201a = 1;
        }
        if (z6 && iArr2[1] == 4) {
            bVar.b = 1;
        }
        fVar.a(dVar, bVar);
        dVar.y(bVar.f3204e);
        dVar.v(bVar.f);
        dVar.f3105w = bVar.f3205h;
        int i3 = bVar.g;
        dVar.f3072P = i3;
        dVar.f3105w = i3 > 0;
        bVar.f3207j = false;
        return bVar.f3206i;
    }

    public Object r(CharSequence charSequence, int i2, int i3, int i4, boolean z2, androidx.emoji2.text.n nVar) {
        int i5;
        char c2;
        androidx.emoji2.text.o oVar = new androidx.emoji2.text.o((androidx.emoji2.text.r) ((H0.n) this.f460c).f261c);
        int iCodePointAt = Character.codePointAt(charSequence, i2);
        boolean zC = true;
        int i6 = 0;
        int iCharCount = i2;
        loop0: while (true) {
            i5 = iCharCount;
            while (true) {
                if (iCharCount < i3 && i6 < i4 && zC) {
                    SparseArray sparseArray = oVar.f1209c.f1218a;
                    androidx.emoji2.text.r rVar = sparseArray == null ? null : (androidx.emoji2.text.r) sparseArray.get(iCodePointAt);
                    if (oVar.f1208a == 2) {
                        if (rVar != null) {
                            oVar.f1209c = rVar;
                            oVar.f++;
                        } else {
                            if (iCodePointAt == 65038) {
                                oVar.a();
                            } else if (iCodePointAt != 65039) {
                                androidx.emoji2.text.r rVar2 = oVar.f1209c;
                                if (rVar2.b != null) {
                                    if (oVar.f != 1) {
                                        oVar.f1210d = rVar2;
                                        oVar.a();
                                    } else if (oVar.b()) {
                                        oVar.f1210d = oVar.f1209c;
                                        oVar.a();
                                    } else {
                                        oVar.a();
                                    }
                                    c2 = 3;
                                } else {
                                    oVar.a();
                                }
                            }
                            c2 = 1;
                        }
                        c2 = 2;
                    } else if (rVar == null) {
                        oVar.a();
                        c2 = 1;
                    } else {
                        oVar.f1208a = 2;
                        oVar.f1209c = rVar;
                        oVar.f = 1;
                        c2 = 2;
                    }
                    oVar.f1211e = iCodePointAt;
                    if (c2 == 1) {
                        iCharCount = Character.charCount(Character.codePointAt(charSequence, i5)) + i5;
                        if (iCharCount >= i3) {
                            break;
                        }
                        iCodePointAt = Character.codePointAt(charSequence, iCharCount);
                        break;
                    }
                    if (c2 == 2) {
                        int iCharCount2 = Character.charCount(iCodePointAt) + iCharCount;
                        if (iCharCount2 < i3) {
                            iCodePointAt = Character.codePointAt(charSequence, iCharCount2);
                        }
                        iCharCount = iCharCount2;
                    } else if (c2 == 3) {
                        if (!z2 && n(charSequence, i5, iCharCount, oVar.f1210d.b)) {
                            break;
                        }
                        zC = nVar.c(charSequence, i5, iCharCount, oVar.f1210d.b);
                        i6++;
                        break;
                    }
                } else {
                    break loop0;
                }
            }
        }
        if (oVar.f1208a == 2 && oVar.f1209c.b != null && ((oVar.f > 1 || oVar.b()) && i6 < i4 && zC && (z2 || !n(charSequence, i5, iCharCount, oVar.f1209c.b)))) {
            nVar.c(charSequence, i5, iCharCount, oVar.f1209c.b);
        }
        return nVar.h();
    }

    public void s() {
        ((TypedArray) this.f460c).recycle();
    }

    public void t(p032t.e eVar, int i2, int i3) {
        int i4 = eVar.f3073Q;
        int i5 = eVar.f3074R;
        eVar.f3073Q = 0;
        eVar.f3074R = 0;
        eVar.y(i2);
        eVar.v(i3);
        if (i4 < 0) {
            eVar.f3073Q = 0;
        } else {
            eVar.f3073Q = i4;
        }
        if (i5 < 0) {
            eVar.f3074R = 0;
        } else {
            eVar.f3074R = i5;
        }
        ((p032t.e) this.f461d).E();
    }

    public String toString() {
        switch (this.f459a) {
            case 1:
                return ((C0036c) this.f460c).toString() + ", hidden list:" + ((ArrayList) this.f461d).size();
            default:
                return super.toString();
        }
    }

    public void u(View view) {
        if (((ArrayList) this.f461d).remove(view)) {
            Z.C c2 = (Z.C) this.b;
            Z.a0 a0VarI = RecyclerView.I(view);
            if (a0VarI != null) {
                int i2 = a0VarI.f718p;
                RecyclerView recyclerView = c2.f649a;
                if (recyclerView.L()) {
                    a0VarI.f719q = i2;
                    recyclerView.f1567p0.add(a0VarI);
                } else {
                    WeakHashMap weakHashMap = J.f401a;
                    a0VarI.f706a.setImportantForAccessibility(i2);
                }
                a0VarI.f718p = 0;
            }
        }
    }

    public C0018j(Runnable runnable) {
        this.f459a = 0;
        this.f460c = new CopyOnWriteArrayList();
        this.f461d = new HashMap();
        this.b = runnable;
    }

    public C0018j(Context context, TypedArray typedArray) {
        this.f459a = 4;
        this.b = context;
        this.f460c = typedArray;
    }

    public C0018j(Context context, LocationManager locationManager) {
        this.f459a = 3;
        this.f461d = new p006e.G();
        this.b = context;
        this.f460c = locationManager;
    }

    public C0018j(p032t.e eVar) {
        this.f459a = 5;
        this.b = new ArrayList();
        this.f460c = new p034u.b();
        this.f461d = eVar;
    }

    public C0018j(H0.n nVar, F0.e eVar, androidx.emoji2.text.d dVar, Set set) {
        this.f459a = 2;
        this.b = eVar;
        this.f460c = nVar;
        this.f461d = dVar;
        if (set.isEmpty()) {
            return;
        }
        Iterator it = set.iterator();
        while (it.hasNext()) {
            int[] iArr = (int[]) it.next();
            String str = new String(iArr, 0, iArr.length);
            r(str, 0, str.length(), 1, true, new C.g(16, str));
        }
    }
}
