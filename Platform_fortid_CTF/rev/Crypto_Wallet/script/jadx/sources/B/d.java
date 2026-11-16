package B;

import K.C0018j;
import K.J;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.content.res.XmlResourceParser;
import android.graphics.LinearGradient;
import android.graphics.RadialGradient;
import android.graphics.Shader;
import android.graphics.SweepGradient;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.util.Xml;
import android.widget.ImageView;
import f1.t;
import f1.v;
import java.util.ArrayList;
import org.xmlpull.v1.XmlPullParserException;
import p013j.AbstractC0137m0;
import p013j.C0151u;
import p013j.T0;

/* JADX INFO: loaded from: classes.dex */
public final class d implements f1.n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f12a;
    public final Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public Object f13c;

    public d(int i2, f1.k kVar, f1.e eVar) {
        this.f12a = i2;
        this.b = kVar;
        this.f13c = eVar;
    }

    public static d c(Resources resources, int i2, Resources.Theme theme) {
        int next;
        float f;
        float f2;
        float f3;
        int i3;
        Shader radialGradient;
        Shader.TileMode tileMode;
        Shader.TileMode tileMode2;
        XmlResourceParser xml = resources.getXml(i2);
        AttributeSet attributeSetAsAttributeSet = Xml.asAttributeSet(xml);
        do {
            next = xml.next();
            if (next == 2) {
                break;
            }
        } while (next != 1);
        if (next != 2) {
            throw new XmlPullParserException("No start tag found");
        }
        String name = xml.getName();
        name.getClass();
        if (!name.equals("gradient")) {
            if (name.equals("selector")) {
                ColorStateList colorStateListB = c.b(resources, xml, attributeSetAsAttributeSet, theme);
                return new d((Shader) null, colorStateListB, colorStateListB.getDefaultColor());
            }
            throw new XmlPullParserException(xml.getPositionDescription() + ": unsupported complex color tag " + name);
        }
        String name2 = xml.getName();
        if (!name2.equals("gradient")) {
            throw new XmlPullParserException(xml.getPositionDescription() + ": invalid gradient color tag " + name2);
        }
        TypedArray typedArrayF = b.f(resources, theme, attributeSetAsAttributeSet, p041y.a.f3486d);
        float f4 = !b.c(xml, "startX") ? 0.0f : typedArrayF.getFloat(8, 0.0f);
        float f5 = !b.c(xml, "startY") ? 0.0f : typedArrayF.getFloat(9, 0.0f);
        float f6 = !b.c(xml, "endX") ? 0.0f : typedArrayF.getFloat(10, 0.0f);
        float f7 = !b.c(xml, "endY") ? 0.0f : typedArrayF.getFloat(11, 0.0f);
        float f8 = !b.c(xml, "centerX") ? 0.0f : typedArrayF.getFloat(3, 0.0f);
        float f9 = !b.c(xml, "centerY") ? 0.0f : typedArrayF.getFloat(4, 0.0f);
        int i4 = !b.c(xml, "type") ? 0 : typedArrayF.getInt(2, 0);
        int color = !b.c(xml, "startColor") ? 0 : typedArrayF.getColor(0, 0);
        boolean zC = b.c(xml, "centerColor");
        int color2 = !b.c(xml, "centerColor") ? 0 : typedArrayF.getColor(7, 0);
        int color3 = !b.c(xml, "endColor") ? 0 : typedArrayF.getColor(1, 0);
        int i5 = !b.c(xml, "tileMode") ? 0 : typedArrayF.getInt(6, 0);
        float f10 = !b.c(xml, "gradientRadius") ? 0.0f : typedArrayF.getFloat(5, 0.0f);
        typedArrayF.recycle();
        int depth = xml.getDepth() + 1;
        float f11 = f10;
        ArrayList arrayList = new ArrayList(20);
        float f12 = f7;
        ArrayList arrayList2 = new ArrayList(20);
        while (true) {
            int next2 = xml.next();
            f = f6;
            if (next2 == 1) {
                f2 = f5;
                break;
            }
            int depth2 = xml.getDepth();
            f2 = f5;
            if (depth2 < depth && next2 == 3) {
                break;
            }
            if (next2 == 2 && depth2 <= depth && xml.getName().equals("item")) {
                TypedArray typedArrayF2 = b.f(resources, theme, attributeSetAsAttributeSet, p041y.a.f3487e);
                boolean zHasValue = typedArrayF2.hasValue(0);
                boolean zHasValue2 = typedArrayF2.hasValue(1);
                if (!zHasValue || !zHasValue2) {
                    throw new XmlPullParserException(xml.getPositionDescription() + ": <item> tag requires a 'color' attribute and a 'offset' attribute!");
                }
                int color4 = typedArrayF2.getColor(0, 0);
                float f13 = typedArrayF2.getFloat(1, 0.0f);
                typedArrayF2.recycle();
                arrayList2.add(Integer.valueOf(color4));
                arrayList.add(Float.valueOf(f13));
            }
            f6 = f;
            f5 = f2;
        }
        i iVar = arrayList2.size() > 0 ? new i(arrayList2, arrayList) : null;
        if (iVar == null) {
            iVar = zC ? new i(color, color2, color3) : new i(color, color3);
        }
        if (i4 == 1) {
            float f14 = f8;
            i3 = 0;
            if (f11 <= 0.0f) {
                f3 = f9;
                throw new XmlPullParserException("<gradient> tag requires 'gradientRadius' attribute with radial type");
            }
            if (i5 == 1) {
                f3 = f9;
                tileMode = Shader.TileMode.REPEAT;
            } else if (i5 != 2) {
                f3 = f9;
                tileMode = Shader.TileMode.CLAMP;
            } else {
                f3 = f9;
                tileMode = Shader.TileMode.MIRROR;
            }
            radialGradient = new RadialGradient(f14, f3, f11, (int[]) iVar.b, (float[]) iVar.f24c, tileMode);
        } else if (i4 != 2) {
            if (i5 != 1) {
                tileMode2 = i5 != 2 ? Shader.TileMode.CLAMP : Shader.TileMode.MIRROR;
            } else {
                tileMode2 = Shader.TileMode.REPEAT;
            }
            Shader.TileMode tileMode3 = tileMode2;
            i3 = 0;
            radialGradient = new LinearGradient(f4, f2, f, f12, (int[]) iVar.b, (float[]) iVar.f24c, tileMode3);
        } else {
            i3 = 0;
            radialGradient = new SweepGradient(f8, f9, (int[]) iVar.b, (float[]) iVar.f24c);
        }
        return new d(radialGradient, (ColorStateList) null, i3);
    }

    /* JADX WARN: Code duplicated, block: B:61:0x010b A[PHI: r14
      0x010b: PHI (r14v6 f1.k) = (r14v4 f1.k), (r14v9 f1.k), (r14v9 f1.k), (r14v9 f1.k), (r14v9 f1.k) binds: [B:44:0x00a7, B:46:0x00b3, B:48:0x00bf, B:50:0x00cb, B:56:0x00d9] A[DONT_GENERATE, DONT_INLINE]] */
    @Override // f1.n
    public f1.o a(f1.o oVar) {
        f1.k kVarT;
        f1.k[] kVarArr;
        f1.k[] kVarArr2;
        int length;
        int i2;
        f1.k kVarB;
        int i3;
        f1.k[] kVarArr3;
        f1.k[] kVarArr4;
        v vVarG = null;
        t tVar = oVar instanceof t ? (t) oVar : null;
        int iMax = Math.max(2, Math.min(16, this.f12a));
        int i4 = 1 << (iMax - 2);
        if (tVar != null && tVar.f >= Math.max(tVar.b, iMax) && (kVarArr3 = tVar.f2364c) != null && kVarArr3.length >= i4 && (kVarArr4 = tVar.f2365d) != null && kVarArr4.length >= i4) {
            int i5 = tVar.f2363a;
            if (i5 > 0) {
                tVar.f2363a = i5 - 1;
            }
            return tVar;
        }
        t tVar2 = new t();
        if (tVar != null) {
            int i6 = tVar.f2363a;
            if (i6 > 0) {
                i6--;
                tVar.f2363a = i6;
            }
            tVar2.f2363a = i6;
            tVar2.b = tVar.b;
            kVarArr = tVar.f2364c;
            kVarArr2 = tVar.f2365d;
            kVarT = tVar.f2366e;
        } else {
            kVarT = null;
            kVarArr = null;
            kVarArr2 = null;
        }
        int iMin = Math.min(16, Math.max(tVar2.b, iMax));
        int i7 = 1 << (iMin - 2);
        int i8 = 0;
        if (kVarArr == null) {
            kVarArr = v.f2370j;
            length = 0;
        } else {
            length = kVarArr.length;
        }
        if (length < i7) {
            f1.k[] kVarArr5 = new f1.k[i7];
            System.arraycopy(kVarArr, 0, kVarArr5, 0, kVarArr.length);
            if (i7 == 1) {
                kVarArr5[0] = ((f1.k) this.b).l();
            } else {
                if (length == 0) {
                    kVarArr5[0] = (f1.k) this.b;
                    i2 = 1;
                } else {
                    i2 = length;
                }
                if (i7 == 2) {
                    kVarArr5[1] = ((f1.k) this.b).r();
                } else {
                    f1.k kVarA = kVarArr5[i2 - 1];
                    if (kVarT == null) {
                        kVarT = kVarArr5[0].t();
                        if (kVarT.i() || ((f1.e) this.f13c).f2333a.a() != 1 || ((f1.e) this.f13c).i() < 64 || !((i3 = ((f1.e) this.f13c).f) == 2 || i3 == 3 || i3 == 4)) {
                            kVarB = kVarT;
                        } else {
                            vVarG = kVarT.g();
                            kVarB = ((f1.e) this.f13c).b(kVarT.b.w(), kVarT.f().w());
                            v vVarR = vVarG.r();
                            kVarA = kVarA.p(vVarR).q(vVarR.l(vVarG));
                            if (length == 0) {
                                kVarArr5[0] = kVarA;
                            }
                        }
                    } else {
                        kVarB = kVarT;
                    }
                    while (i2 < i7) {
                        kVarA = kVarA.a(kVarB);
                        kVarArr5[i2] = kVarA;
                        i2++;
                    }
                }
                ((f1.e) this.f13c).l(kVarArr5, length, i7 - length, vVarG);
            }
            kVarArr = kVarArr5;
        }
        if (kVarArr2 == null) {
            kVarArr2 = new f1.k[i7];
        } else {
            int length2 = kVarArr2.length;
            if (length2 < i7) {
                f1.k[] kVarArr6 = new f1.k[i7];
                System.arraycopy(kVarArr2, 0, kVarArr6, 0, kVarArr2.length);
                i8 = length2;
                kVarArr2 = kVarArr6;
            } else {
                i8 = length2;
            }
        }
        while (i8 < i7) {
            kVarArr2[i8] = kVarArr[i8].k();
            i8++;
        }
        tVar2.f2364c = kVarArr;
        tVar2.f2365d = kVarArr2;
        tVar2.f2366e = kVarT;
        tVar2.f = iMin;
        return tVar2;
    }

    public void b() {
        T0 t1;
        ImageView imageView = (ImageView) this.b;
        Drawable drawable = imageView.getDrawable();
        if (drawable != null) {
            AbstractC0137m0.a(drawable);
        }
        if (drawable == null || (t1 = (T0) this.f13c) == null) {
            return;
        }
        C0151u.e(drawable, t1, imageView.getDrawableState());
    }

    public boolean d() {
        ColorStateList colorStateList;
        return ((Shader) this.b) == null && (colorStateList = (ColorStateList) this.f13c) != null && colorStateList.isStateful();
    }

    public void e(AttributeSet attributeSet, int i2) {
        int resourceId;
        ImageView imageView = (ImageView) this.b;
        Context context = imageView.getContext();
        int[] iArr = p004d.a.f;
        C0018j c0018jQ = C0018j.q(context, attributeSet, iArr, i2);
        J.k(imageView, imageView.getContext(), iArr, attributeSet, (TypedArray) c0018jQ.f460c, i2);
        try {
            Drawable drawable = imageView.getDrawable();
            TypedArray typedArray = (TypedArray) c0018jQ.f460c;
            if (drawable == null && (resourceId = typedArray.getResourceId(1, -1)) != -1 && (drawable = P.e.s(imageView.getContext(), resourceId)) != null) {
                imageView.setImageDrawable(drawable);
            }
            if (drawable != null) {
                AbstractC0137m0.a(drawable);
            }
            if (typedArray.hasValue(2)) {
                imageView.setImageTintList(c0018jQ.g(2));
            }
            if (typedArray.hasValue(3)) {
                imageView.setImageTintMode(AbstractC0137m0.b(typedArray.getInt(3, -1), null));
            }
        } finally {
            c0018jQ.s();
        }
    }

    public d(ImageView imageView) {
        this.f12a = 0;
        this.b = imageView;
    }

    public d(Shader shader, ColorStateList colorStateList, int i2) {
        this.b = shader;
        this.f13c = colorStateList;
        this.f12a = i2;
    }
}
