package B;

import K.AbstractC0033z;
import K.C0022n;
import K.InterfaceC0023o;
import K.K;
import K.f0;
import K.h0;
import Z.J;
import Z.a0;
import Z.g0;
import Z.j0;
import Z.k0;
import android.animation.Animator;
import android.content.Context;
import android.content.res.XmlResourceParser;
import android.graphics.Rect;
import android.text.Spannable;
import android.text.SpannableString;
import android.util.Log;
import android.util.SparseArray;
import android.util.SparseIntArray;
import android.util.Xml;
import android.view.ActionMode;
import android.view.Menu;
import android.view.View;
import android.view.ViewGroup;
import android.view.animation.Animation;
import android.widget.EditText;
import androidx.emoji2.text.u;
import androidx.emoji2.text.x;
import androidx.fragment.app.AbstractComponentCallbacksC0075q;
import androidx.fragment.app.G;
import androidx.fragment.app.Q;
import androidx.lifecycle.L;
import androidx.lifecycle.M;
import androidx.lifecycle.r;
import com.google.android.material.bottomsheet.BottomSheetBehavior;
import f1.t;
import f1.v;
import java.io.IOException;
import java.io.PrintWriter;
import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.WeakHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import org.xmlpull.v1.XmlPullParserException;
import p006e.AbstractActivityC0104h;
import p006e.q;
import p006e.z;
import p011i.B;

/* JADX INFO: loaded from: classes.dex */
public final class i implements androidx.emoji2.text.n, G.c, f1.n, InterfaceC0023o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f23a;
    public Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public Object f24c;

    public /* synthetic */ i(int i2, boolean z2) {
        this.f23a = i2;
    }

    public static i y(r rVar) {
        return new i(rVar, ((M) rVar).c());
    }

    public static int z(int i2, int i3) {
        int i4 = 0;
        int i5 = 0;
        for (int i6 = 0; i6 < i2; i6++) {
            i4++;
            if (i4 == i3) {
                i5++;
                i4 = 0;
            } else if (i4 > i3) {
                i5++;
                i4 = 1;
            }
        }
        return i4 + 1 > i3 ? i5 + 1 : i5;
    }

    public void A() {
        ((SparseIntArray) this.b).clear();
    }

    public boolean B(View view) {
        J j2 = (J) this.b;
        int iD = j2.d();
        int iC = j2.c();
        int iB = j2.b(view);
        int iA = j2.a(view);
        j0 j0Var = (j0) this.f24c;
        j0Var.b = iD;
        j0Var.f787c = iC;
        j0Var.f788d = iB;
        j0Var.f789e = iA;
        j0Var.f786a = 24579;
        return j0Var.a();
    }

    public void C(int i2, int i3) {
        int[] iArr = (int[]) this.b;
        if (iArr == null || i2 >= iArr.length) {
            return;
        }
        int i4 = i2 + i3;
        w(i4);
        int[] iArr2 = (int[]) this.b;
        System.arraycopy(iArr2, i2, iArr2, i4, (iArr2.length - i2) - i3);
        Arrays.fill((int[]) this.b, i2, i4, -1);
        ArrayList arrayList = (ArrayList) this.f24c;
        if (arrayList == null) {
            return;
        }
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            g0 g0Var = (g0) ((ArrayList) this.f24c).get(size);
            int i5 = g0Var.g;
            if (i5 >= i2) {
                g0Var.g = i5 + i3;
            }
        }
    }

    public void D(int i2, int i3) {
        int[] iArr = (int[]) this.b;
        if (iArr == null || i2 >= iArr.length) {
            return;
        }
        int i4 = i2 + i3;
        w(i4);
        int[] iArr2 = (int[]) this.b;
        System.arraycopy(iArr2, i4, iArr2, i2, (iArr2.length - i2) - i3);
        int[] iArr3 = (int[]) this.b;
        Arrays.fill(iArr3, iArr3.length - i3, iArr3.length, -1);
        ArrayList arrayList = (ArrayList) this.f24c;
        if (arrayList == null) {
            return;
        }
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            g0 g0Var = (g0) ((ArrayList) this.f24c).get(size);
            int i5 = g0Var.g;
            if (i5 >= i2) {
                if (i5 < i4) {
                    ((ArrayList) this.f24c).remove(size);
                } else {
                    g0Var.g = i5 - i3;
                }
            }
        }
    }

    public void E(p009h.a aVar) {
        H0.n nVar = (H0.n) this.b;
        ((ActionMode.Callback) nVar.f260a).onDestroyActionMode(nVar.f(aVar));
        z zVar = (z) this.f24c;
        if (zVar.f2239w != null) {
            zVar.f2228l.getDecorView().removeCallbacks(zVar.f2240x);
        }
        if (zVar.f2238v != null) {
            K k2 = zVar.f2241y;
            if (k2 != null) {
                k2.b();
            }
            K kA = K.J.a(zVar.f2238v);
            kA.a(0.0f);
            zVar.f2241y = kA;
            kA.d(new q(2, this));
        }
        zVar.f2237u = null;
        ViewGroup viewGroup = zVar.f2195A;
        WeakHashMap weakHashMap = K.J.f401a;
        AbstractC0033z.c(viewGroup);
        zVar.H();
    }

    public boolean F(p009h.a aVar, p011i.m mVar) {
        ViewGroup viewGroup = ((z) this.f24c).f2195A;
        WeakHashMap weakHashMap = K.J.f401a;
        AbstractC0033z.c(viewGroup);
        H0.n nVar = (H0.n) this.b;
        p009h.e eVarF = nVar.f(aVar);
        p023o.j jVar = (p023o.j) nVar.f262d;
        Menu b = (Menu) jVar.get(mVar);
        if (b == null) {
            b = new B((Context) nVar.b, mVar);
            jVar.put(mVar, b);
        }
        return ((ActionMode.Callback) nVar.f260a).onPrepareActionMode(eVarF, b);
    }

    public void G(H.i iVar) {
        int i2 = iVar.b;
        H.o oVar = (H.o) this.f24c;
        C.g gVar = (C.g) this.b;
        if (i2 == 0) {
            oVar.execute(new H.a(gVar, 0, iVar.f202a));
        } else {
            oVar.execute(new H.b(gVar, i2, 0));
        }
    }

    /* JADX WARN: Code duplicated, block: B:60:0x00ed  */
    public void H(Context context, XmlResourceParser xmlResourceParser) {
        p036v.m mVar = new p036v.m();
        int attributeCount = xmlResourceParser.getAttributeCount();
        for (int i2 = 0; i2 < attributeCount; i2++) {
            if ("id".equals(xmlResourceParser.getAttributeName(i2))) {
                String attributeValue = xmlResourceParser.getAttributeValue(i2);
                int identifier = attributeValue.contains("/") ? context.getResources().getIdentifier(attributeValue.substring(attributeValue.indexOf(47) + 1), "id", context.getPackageName()) : -1;
                if (identifier == -1) {
                    if (attributeValue.length() > 1) {
                        identifier = Integer.parseInt(attributeValue.substring(1));
                    } else {
                        Log.e("ConstraintLayoutStates", "error in parsing id");
                    }
                }
                try {
                    int eventType = xmlResourceParser.getEventType();
                    p036v.h hVarD = null;
                    while (eventType != 1) {
                        if (eventType == 0) {
                            xmlResourceParser.getName();
                        } else if (eventType == 2) {
                            switch (xmlResourceParser.getName()) {
                                case "Constraint":
                                    hVarD = p036v.m.d(context, Xml.asAttributeSet(xmlResourceParser));
                                    break;
                                case "Guideline":
                                    hVarD = p036v.m.d(context, Xml.asAttributeSet(xmlResourceParser));
                                    hVarD.f3377d.f3405a = true;
                                    break;
                                case "Barrier":
                                    hVarD = p036v.m.d(context, Xml.asAttributeSet(xmlResourceParser));
                                    hVarD.f3377d.f3409c0 = 1;
                                    break;
                                case "PropertySet":
                                    if (hVarD == null) {
                                        throw new RuntimeException("XML parser error must be within a Constraint " + xmlResourceParser.getLineNumber());
                                    }
                                    hVarD.b.a(context, Xml.asAttributeSet(xmlResourceParser));
                                    break;
                                    break;
                                case "Transform":
                                    if (hVarD == null) {
                                        throw new RuntimeException("XML parser error must be within a Constraint " + xmlResourceParser.getLineNumber());
                                    }
                                    hVarD.f3378e.a(context, Xml.asAttributeSet(xmlResourceParser));
                                    break;
                                    break;
                                case "Layout":
                                    if (hVarD == null) {
                                        throw new RuntimeException("XML parser error must be within a Constraint " + xmlResourceParser.getLineNumber());
                                    }
                                    hVarD.f3377d.a(context, Xml.asAttributeSet(xmlResourceParser));
                                    break;
                                    break;
                                case "Motion":
                                    if (hVarD == null) {
                                        throw new RuntimeException("XML parser error must be within a Constraint " + xmlResourceParser.getLineNumber());
                                    }
                                    hVarD.f3376c.a(context, Xml.asAttributeSet(xmlResourceParser));
                                    break;
                                    break;
                                case "CustomAttribute":
                                    if (hVarD == null) {
                                        throw new RuntimeException("XML parser error must be within a Constraint " + xmlResourceParser.getLineNumber());
                                    }
                                    p036v.b.a(context, xmlResourceParser, hVarD.f);
                                    break;
                                    break;
                            }
                        } else if (eventType != 3) {
                            continue;
                        } else {
                            String name = xmlResourceParser.getName();
                            if ("ConstraintSet".equals(name)) {
                                ((SparseArray) this.f24c).put(identifier, mVar);
                                return;
                            } else if (name.equalsIgnoreCase("Constraint")) {
                                mVar.f3456c.put(Integer.valueOf(hVarD.f3375a), hVarD);
                                hVarD = null;
                            }
                        }
                        eventType = xmlResourceParser.next();
                    }
                } catch (IOException e2) {
                    e2.printStackTrace();
                } catch (XmlPullParserException e3) {
                    e3.printStackTrace();
                }
                ((SparseArray) this.f24c).put(identifier, mVar);
                return;
            }
        }
    }

    public C0022n I(a0 a0Var, int i2) {
        k0 k0Var;
        C0022n c0022n;
        p023o.j jVar = (p023o.j) this.b;
        int iD = jVar.d(a0Var);
        if (iD >= 0 && (k0Var = (k0) jVar.i(iD)) != null) {
            int i3 = k0Var.f792a;
            if ((i3 & i2) != 0) {
                int i4 = i3 & (~i2);
                k0Var.f792a = i4;
                if (i2 == 4) {
                    c0022n = k0Var.b;
                } else {
                    if (i2 != 8) {
                        throw new IllegalArgumentException("Must provide flag PRE or POST");
                    }
                    c0022n = k0Var.f793c;
                }
                if ((i4 & 12) == 0) {
                    jVar.g(iD);
                    k0Var.f792a = 0;
                    k0Var.b = null;
                    k0Var.f793c = null;
                    k0.f791d.c(k0Var);
                }
                return c0022n;
            }
        }
        return null;
    }

    public void J(a0 a0Var) {
        k0 k0Var = (k0) ((p023o.j) this.b).get(a0Var);
        if (k0Var == null) {
            return;
        }
        k0Var.f792a &= -2;
    }

    public void K(a0 a0Var) {
        p023o.h hVar = (p023o.h) this.f24c;
        for (int iE = hVar.e() - 1; iE >= 0; iE--) {
            if (a0Var == hVar.f(iE)) {
                Object[] objArr = hVar.f2914c;
                Object obj = objArr[iE];
                Object obj2 = p023o.i.f2916a;
                if (obj == obj2) {
                    break;
                }
                objArr[iE] = obj2;
                hVar.f2913a = true;
                break;
            }
        }
        k0 k0Var = (k0) ((p023o.j) this.b).remove(a0Var);
        if (k0Var != null) {
            k0Var.f792a = 0;
            k0Var.b = null;
            k0Var.f793c = null;
            k0.f791d.c(k0Var);
        }
    }

    public void L(int i2, int i3, int i4, int i5) {
        p021n.a aVar = (p021n.a) this.f24c;
        aVar.f2886d.set(i2, i3, i4, i5);
        Rect rect = aVar.f2885c;
        super/*android.view.View*/.setPadding(i2 + rect.left, i3 + rect.top, i4 + rect.right, i5 + rect.bottom);
    }

    @Override // f1.n
    public f1.o a(f1.o oVar) {
        f1.k[] kVarArr;
        f1.k[] kVarArr2;
        switch (this.f23a) {
            case 15:
                t tVar = oVar instanceof t ? (t) oVar : null;
                t tVar2 = (t) this.b;
                int i2 = tVar2.f;
                int length = tVar2.f2364c.length;
                if (tVar == null || tVar.f < i2 || (kVarArr = tVar.f2364c) == null || kVarArr.length < length || (kVarArr2 = tVar.f2365d) == null || kVarArr2.length < length) {
                    tVar = new t();
                    tVar.f2363a = tVar2.f2363a;
                    f1.k kVar = ((t) this.b).f2366e;
                    if (kVar != null) {
                        tVar.f2366e = kVar.p((v) ((C.g) this.f24c).b);
                    }
                    f1.k[] kVarArr3 = ((t) this.b).f2364c;
                    int length2 = kVarArr3.length;
                    f1.k[] kVarArr4 = new f1.k[length2];
                    for (int i3 = 0; i3 < kVarArr3.length; i3++) {
                        kVarArr4[i3] = kVarArr3[i3].p((v) ((C.g) this.f24c).b);
                    }
                    tVar.f2364c = kVarArr4;
                    tVar.f = i2;
                    f1.k[] kVarArr5 = new f1.k[length2];
                    for (int i4 = 0; i4 < length2; i4++) {
                        kVarArr5[i4] = kVarArr4[i4].k();
                    }
                    tVar.f2365d = kVarArr5;
                } else {
                    int i5 = tVar.f2363a;
                    if (i5 > 0) {
                        tVar.f2363a = i5 - 1;
                    }
                }
                return tVar;
            default:
                g1.a aVar = oVar instanceof g1.a ? (g1.a) oVar : null;
                i iVar = (i) this.b;
                if (aVar != null && aVar.f2373a == iVar && aVar.b != null) {
                    return aVar;
                }
                f1.k kVarP = ((f1.k) this.f24c).p((v) ((C.g) iVar.f24c).b);
                g1.a aVar2 = new g1.a();
                aVar2.f2373a = iVar;
                aVar2.b = kVarP;
                return aVar2;
        }
    }

    /* JADX WARN: Code duplicated, block: B:33:0x0088  */
    @Override // K.InterfaceC0023o
    public h0 b(View view, h0 h0Var) {
        boolean z2;
        p044z0.m mVar = (p044z0.m) this.f24c;
        int i2 = mVar.f3580a;
        I.f fVar = (I.f) this.b;
        f0 f0Var = h0Var.f456a;
        C.d dVarF = f0Var.f(7);
        C.d dVarF2 = f0Var.f(32);
        int i3 = dVarF.b;
        BottomSheetBehavior bottomSheetBehavior = (BottomSheetBehavior) fVar.b;
        bottomSheetBehavior.f1701w = i3;
        boolean zE = p044z0.k.e(view);
        int paddingBottom = view.getPaddingBottom();
        int paddingLeft = view.getPaddingLeft();
        int paddingRight = view.getPaddingRight();
        boolean z3 = bottomSheetBehavior.f1693o;
        if (z3) {
            int iA = h0Var.a();
            bottomSheetBehavior.f1700v = iA;
            paddingBottom = iA + mVar.f3581c;
        }
        int i4 = mVar.b;
        boolean z4 = bottomSheetBehavior.f1694p;
        int i5 = dVarF.f45a;
        if (z4) {
            paddingLeft = (zE ? i4 : i2) + i5;
        }
        boolean z5 = bottomSheetBehavior.f1695q;
        int i6 = dVarF.f46c;
        if (z5) {
            if (!zE) {
                i2 = i4;
            }
            paddingRight = i2 + i6;
        }
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        boolean z6 = true;
        if (!bottomSheetBehavior.f1697s || marginLayoutParams.leftMargin == i5) {
            z2 = false;
        } else {
            marginLayoutParams.leftMargin = i5;
            z2 = true;
        }
        if (bottomSheetBehavior.f1698t && marginLayoutParams.rightMargin != i6) {
            marginLayoutParams.rightMargin = i6;
            z2 = true;
        }
        if (bottomSheetBehavior.f1699u) {
            int i7 = marginLayoutParams.topMargin;
            int i8 = dVarF.b;
            if (i7 != i8) {
                marginLayoutParams.topMargin = i8;
            } else {
                z6 = z2;
            }
        } else {
            z6 = z2;
        }
        if (z6) {
            view.setLayoutParams(marginLayoutParams);
        }
        view.setPadding(paddingLeft, view.getPaddingTop(), paddingRight, paddingBottom);
        boolean z7 = fVar.f275a;
        if (z7) {
            bottomSheetBehavior.f1691m = dVarF2.f47d;
        }
        if (z3 || z7) {
            bottomSheetBehavior.I();
        }
        return h0Var;
    }

    @Override // androidx.emoji2.text.n
    public boolean c(CharSequence charSequence, int i2, int i3, u uVar) {
        if ((uVar.f1223c & 4) > 0) {
            return true;
        }
        if (((x) this.b) == null) {
            this.b = new x(charSequence instanceof Spannable ? (Spannable) charSequence : new SpannableString(charSequence));
        }
        ((F0.e) this.f24c).getClass();
        ((x) this.b).setSpan(new androidx.emoji2.text.v(uVar), i2, i3, 33);
        return true;
    }

    public void d(a0 a0Var, C0022n c0022n) {
        p023o.j jVar = (p023o.j) this.b;
        k0 k0VarA = (k0) jVar.get(a0Var);
        if (k0VarA == null) {
            k0VarA = k0.a();
            jVar.put(a0Var, k0VarA);
        }
        k0VarA.f793c = c0022n;
        k0VarA.f792a |= 8;
    }

    public byte[] e(String str, int i2) throws IOException {
        if (i2 < 0 || str.length() - i2 < 0) {
            throw new IndexOutOfBoundsException("invalid offset and/or length specified");
        }
        if ((i2 & 1) != 0) {
            throw new IOException("a hexadecimal encoding must have an even number of characters");
        }
        int i3 = i2 >>> 1;
        byte[] bArr = new byte[i3];
        int i4 = 0;
        for (int i5 = 0; i5 < i3; i5++) {
            char cCharAt = str.charAt(i4);
            byte[] bArr2 = (byte[]) this.f24c;
            i4 += 2;
            int i6 = bArr2[str.charAt(i4 + 1)] | (bArr2[cCharAt] << 4);
            if (i6 < 0) {
                throw new IOException("invalid characters encountered in Hex string");
            }
            bArr[i5] = (byte) i6;
        }
        return bArr;
    }

    public void f(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.f(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void g(boolean z2) {
        G g = (G) this.f24c;
        AbstractActivityC0104h abstractActivityC0104h = g.f1265t.f1427h;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = g.f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.g(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    @Override // androidx.emoji2.text.n
    public Object h() {
        return (x) this.b;
    }

    public void i(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.i(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void j(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.j(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void k(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.k(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void l(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.l(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void m(boolean z2) {
        G g = (G) this.f24c;
        AbstractActivityC0104h abstractActivityC0104h = g.f1265t.f1427h;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = g.f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.m(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void n(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.n(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void o(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.o(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void p(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.p(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    @Override // G.c
    public void q() {
        ((Animator) this.b).end();
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Animator from operation " + ((Q) this.f24c) + " has been canceled.");
        }
    }

    public void r(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.r(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void s(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.s(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void t(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.t(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public String toString() {
        int iLastIndexOf;
        switch (this.f23a) {
            case 2:
                return "Bounds{lower=" + ((C.d) this.b) + " upper=" + ((C.d) this.f24c) + "}";
            case 3:
            default:
                return super.toString();
            case 4:
                StringBuilder sb = new StringBuilder(128);
                sb.append("LoaderManager{");
                sb.append(Integer.toHexString(System.identityHashCode(this)));
                sb.append(" in ");
                r rVar = (r) this.b;
                if (rVar == null) {
                    sb.append("null");
                } else {
                    String simpleName = rVar.getClass().getSimpleName();
                    if (simpleName.length() <= 0 && (iLastIndexOf = (simpleName = rVar.getClass().getName()).lastIndexOf(46)) > 0) {
                        simpleName = simpleName.substring(iLastIndexOf + 1);
                    }
                    sb.append(simpleName);
                    sb.append('{');
                    sb.append(Integer.toHexString(System.identityHashCode(rVar)));
                }
                sb.append("}}");
                return sb.toString();
        }
    }

    public void u(boolean z2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = ((G) this.f24c).f1267v;
        if (abstractComponentCallbacksC0075q != null) {
            abstractComponentCallbacksC0075q.j().f1257l.u(true);
        }
        Iterator it = ((CopyOnWriteArrayList) this.b).iterator();
        if (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
            if (!z2) {
                throw null;
            }
            throw null;
        }
    }

    public void v(String str, PrintWriter printWriter) {
        p023o.k kVar = ((W.a) this.f24c).f611c;
        if (kVar.f2920c > 0) {
            printWriter.print(str);
            printWriter.println("Loaders:");
            if (kVar.f2920c <= 0) {
                return;
            }
            if (kVar.b[0] != null) {
                throw new ClassCastException();
            }
            printWriter.print(str);
            printWriter.print("  #");
            printWriter.print(kVar.f2919a[0]);
            printWriter.print(": ");
            throw null;
        }
    }

    public void w(int i2) {
        int[] iArr = (int[]) this.b;
        if (iArr == null) {
            int[] iArr2 = new int[Math.max(i2, 10) + 1];
            this.b = iArr2;
            Arrays.fill(iArr2, -1);
        } else if (i2 >= iArr.length) {
            int length = iArr.length;
            while (length <= i2) {
                length *= 2;
            }
            int[] iArr3 = new int[length];
            this.b = iArr3;
            System.arraycopy(iArr, 0, iArr3, 0, iArr.length);
            int[] iArr4 = (int[]) this.b;
            Arrays.fill(iArr4, iArr.length, iArr4.length, -1);
        }
    }

    public View x(int i2, int i3, int i4, int i5) {
        View viewU;
        J j2 = (J) this.b;
        int iD = j2.d();
        int iC = j2.c();
        int i6 = i3 > i2 ? 1 : -1;
        View view = null;
        while (i2 != i3) {
            switch (j2.f655a) {
                case 0:
                    viewU = j2.b.u(i2);
                    break;
                default:
                    viewU = j2.b.u(i2);
                    break;
            }
            int iB = j2.b(viewU);
            int iA = j2.a(viewU);
            j0 j0Var = (j0) this.f24c;
            j0Var.b = iD;
            j0Var.f787c = iC;
            j0Var.f788d = iB;
            j0Var.f789e = iA;
            if (i4 != 0) {
                j0Var.f786a = i4;
                if (j0Var.a()) {
                    return viewU;
                }
            }
            if (i5 != 0) {
                j0Var.f786a = i5;
                if (j0Var.a()) {
                    view = viewU;
                }
            }
            i2 += i6;
        }
        return view;
    }

    public i(f1.d dVar, i iVar) {
        this.f23a = 18;
        this.b = iVar;
        this.f24c = new C.g(23, dVar.h((BigInteger) iVar.b));
    }

    public /* synthetic */ i(Object obj, int i2, Object obj2) {
        this.f23a = i2;
        this.b = obj;
        this.f24c = obj2;
    }

    public /* synthetic */ i(Object obj, Object obj2, int i2, boolean z2) {
        this.f23a = i2;
        this.f24c = obj;
        this.b = obj2;
    }

    public i(r rVar, L l2) {
        W.a aVar;
        this.f23a = 4;
        this.b = rVar;
        T0.c.e(l2, "store");
        V.a aVar2 = V.a.b;
        T0.c.e(aVar2, "defaultCreationExtras");
        String canonicalName = W.a.class.getCanonicalName();
        if (canonicalName != null) {
            String strConcat = "androidx.lifecycle.ViewModelProvider.DefaultKey:".concat(canonicalName);
            T0.c.e(strConcat, "key");
            LinkedHashMap linkedHashMap = l2.f1460a;
            androidx.lifecycle.J j2 = (androidx.lifecycle.J) linkedHashMap.get(strConcat);
            if (W.a.class.isInstance(j2)) {
                T0.c.c(j2, "null cannot be cast to non-null type T of androidx.lifecycle.ViewModelProvider.get");
            } else {
                LinkedHashMap linkedHashMap2 = new LinkedHashMap();
                linkedHashMap2.putAll(aVar2.f609a);
                linkedHashMap2.put(androidx.lifecycle.K.b, strConcat);
                try {
                    aVar = new W.a();
                } catch (AbstractMethodError unused) {
                    aVar = new W.a();
                }
                j2 = aVar;
                androidx.lifecycle.J j3 = (androidx.lifecycle.J) linkedHashMap.put(strConcat, j2);
                if (j3 != null) {
                    j3.a();
                }
            }
            this.f24c = (W.a) j2;
            return;
        }
        throw new IllegalArgumentException("Local and anonymous classes can not be ViewModels");
    }

    public i(G g) {
        this.f23a = 13;
        this.b = new CopyOnWriteArrayList();
        this.f24c = g;
    }

    public i(J j2) {
        this.f23a = 7;
        this.b = j2;
        j0 j0Var = new j0();
        j0Var.f786a = 0;
        this.f24c = j0Var;
    }

    public i(Animation animation) {
        this.f23a = 12;
        this.b = animation;
        this.f24c = null;
    }

    public i(Animator animator) {
        this.f23a = 12;
        this.b = null;
        this.f24c = animator;
    }

    public i(ArrayList arrayList, ArrayList arrayList2) {
        this.f23a = 0;
        int size = arrayList.size();
        this.b = new int[size];
        this.f24c = new float[size];
        for (int i2 = 0; i2 < size; i2++) {
            ((int[]) this.b)[i2] = ((Integer) arrayList.get(i2)).intValue();
            ((float[]) this.f24c)[i2] = ((Float) arrayList2.get(i2)).floatValue();
        }
    }

    public i(int i2, int i3) {
        this.f23a = 0;
        this.b = new int[]{i2, i3};
        this.f24c = new float[]{0.0f, 1.0f};
    }

    public i(int i2, int i3, int i4) {
        this.f23a = 0;
        this.b = new int[]{i2, i3, i4};
        this.f24c = new float[]{0.0f, 0.5f, 1.0f};
    }

    public i(EditText editText) {
        this.f23a = 3;
        this.b = editText;
        R.i iVar = new R.i(editText);
        this.f24c = iVar;
        editText.addTextChangedListener(iVar);
        if (R.a.b == null) {
            synchronized (R.a.f582a) {
                try {
                    if (R.a.b == null) {
                        R.a aVar = new R.a();
                        try {
                            R.a.f583c = Class.forName("android.text.DynamicLayout$ChangeWatcher", false, R.a.class.getClassLoader());
                        } catch (Throwable unused) {
                        }
                        R.a.b = aVar;
                    }
                } catch (Throwable th) {
                    throw th;
                }
            }
        }
        editText.setEditableFactory(R.a.b);
    }

    public i(p021n.a aVar) {
        this.f23a = 21;
        this.f24c = aVar;
    }

    public i(int i2) {
        int i3 = 0;
        this.f23a = i2;
        switch (i2) {
            case 8:
                this.b = new p023o.j(0);
                this.f24c = new p023o.h();
                break;
            case 20:
                this.b = new byte[]{48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 97, 98, 99, 100, 101, 102};
                this.f24c = new byte[128];
                int i4 = 0;
                while (true) {
                    byte[] bArr = (byte[]) this.f24c;
                    if (i4 >= bArr.length) {
                        while (true) {
                            byte[] bArr2 = (byte[]) this.b;
                            if (i3 >= bArr2.length) {
                                bArr[65] = bArr[97];
                                bArr[66] = bArr[98];
                                bArr[67] = bArr[99];
                                bArr[68] = bArr[100];
                                bArr[69] = bArr[101];
                                bArr[70] = bArr[102];
                            } else {
                                bArr[bArr2[i3]] = (byte) i3;
                                i3++;
                            }
                        }
                    } else {
                        bArr[i4] = -1;
                        i4++;
                    }
                    break;
                }
                break;
            default:
                this.b = new SparseIntArray();
                this.f24c = new SparseIntArray();
                break;
        }
    }
}
