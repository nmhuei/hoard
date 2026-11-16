package p007e0;

import android.graphics.Matrix;
import android.graphics.Paint;
import java.util.ArrayList;
import p023o.f;

/* JADX INFO: loaded from: classes.dex */
public final class j extends k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Matrix f2266a;
    public final ArrayList b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f2267c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public float f2268d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float f2269e;
    public float f;
    public float g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public float f2270h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public float f2271i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final Matrix f2272j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public String f2273k;

    public j() {
        this.f2266a = new Matrix();
        this.b = new ArrayList();
        this.f2267c = 0.0f;
        this.f2268d = 0.0f;
        this.f2269e = 0.0f;
        this.f = 1.0f;
        this.g = 1.0f;
        this.f2270h = 0.0f;
        this.f2271i = 0.0f;
        this.f2272j = new Matrix();
        this.f2273k = null;
    }

    @Override // p007e0.k
    public final boolean a() {
        int i2 = 0;
        while (true) {
            ArrayList arrayList = this.b;
            if (i2 >= arrayList.size()) {
                return false;
            }
            if (((k) arrayList.get(i2)).a()) {
                return true;
            }
            i2++;
        }
    }

    @Override // p007e0.k
    public final boolean b(int[] iArr) {
        int i2 = 0;
        boolean zB = false;
        while (true) {
            ArrayList arrayList = this.b;
            if (i2 >= arrayList.size()) {
                return zB;
            }
            zB |= ((k) arrayList.get(i2)).b(iArr);
            i2++;
        }
    }

    public final void c() {
        Matrix matrix = this.f2272j;
        matrix.reset();
        matrix.postTranslate(-this.f2268d, -this.f2269e);
        matrix.postScale(this.f, this.g);
        matrix.postRotate(this.f2267c, 0.0f, 0.0f);
        matrix.postTranslate(this.f2270h + this.f2268d, this.f2271i + this.f2269e);
    }

    public String getGroupName() {
        return this.f2273k;
    }

    public Matrix getLocalMatrix() {
        return this.f2272j;
    }

    public float getPivotX() {
        return this.f2268d;
    }

    public float getPivotY() {
        return this.f2269e;
    }

    public float getRotation() {
        return this.f2267c;
    }

    public float getScaleX() {
        return this.f;
    }

    public float getScaleY() {
        return this.g;
    }

    public float getTranslateX() {
        return this.f2270h;
    }

    public float getTranslateY() {
        return this.f2271i;
    }

    public void setPivotX(float f) {
        if (f != this.f2268d) {
            this.f2268d = f;
            c();
        }
    }

    public void setPivotY(float f) {
        if (f != this.f2269e) {
            this.f2269e = f;
            c();
        }
    }

    public void setRotation(float f) {
        if (f != this.f2267c) {
            this.f2267c = f;
            c();
        }
    }

    public void setScaleX(float f) {
        if (f != this.f) {
            this.f = f;
            c();
        }
    }

    public void setScaleY(float f) {
        if (f != this.g) {
            this.g = f;
            c();
        }
    }

    public void setTranslateX(float f) {
        if (f != this.f2270h) {
            this.f2270h = f;
            c();
        }
    }

    public void setTranslateY(float f) {
        if (f != this.f2271i) {
            this.f2271i = f;
            c();
        }
    }

    public j(j jVar, f fVar) {
        l hVar;
        this.f2266a = new Matrix();
        this.b = new ArrayList();
        this.f2267c = 0.0f;
        this.f2268d = 0.0f;
        this.f2269e = 0.0f;
        this.f = 1.0f;
        this.g = 1.0f;
        this.f2270h = 0.0f;
        this.f2271i = 0.0f;
        Matrix matrix = new Matrix();
        this.f2272j = matrix;
        this.f2273k = null;
        this.f2267c = jVar.f2267c;
        this.f2268d = jVar.f2268d;
        this.f2269e = jVar.f2269e;
        this.f = jVar.f;
        this.g = jVar.g;
        this.f2270h = jVar.f2270h;
        this.f2271i = jVar.f2271i;
        String str = jVar.f2273k;
        this.f2273k = str;
        if (str != null) {
            fVar.put(str, this);
        }
        matrix.set(jVar.f2272j);
        ArrayList arrayList = jVar.b;
        for (int i2 = 0; i2 < arrayList.size(); i2++) {
            Object obj = arrayList.get(i2);
            if (obj instanceof j) {
                this.b.add(new j((j) obj, fVar));
            } else {
                if (obj instanceof i) {
                    i iVar = (i) obj;
                    i iVar2 = new i(iVar);
                    iVar2.f2258e = 0.0f;
                    iVar2.g = 1.0f;
                    iVar2.f2259h = 1.0f;
                    iVar2.f2260i = 0.0f;
                    iVar2.f2261j = 1.0f;
                    iVar2.f2262k = 0.0f;
                    iVar2.f2263l = Paint.Cap.BUTT;
                    iVar2.f2264m = Paint.Join.MITER;
                    iVar2.f2265n = 4.0f;
                    iVar2.f2257d = iVar.f2257d;
                    iVar2.f2258e = iVar.f2258e;
                    iVar2.g = iVar.g;
                    iVar2.f = iVar.f;
                    iVar2.f2275c = iVar.f2275c;
                    iVar2.f2259h = iVar.f2259h;
                    iVar2.f2260i = iVar.f2260i;
                    iVar2.f2261j = iVar.f2261j;
                    iVar2.f2262k = iVar.f2262k;
                    iVar2.f2263l = iVar.f2263l;
                    iVar2.f2264m = iVar.f2264m;
                    iVar2.f2265n = iVar.f2265n;
                    hVar = iVar2;
                } else if (obj instanceof h) {
                    hVar = new h((h) obj);
                } else {
                    throw new IllegalStateException("Unknown object in the tree!");
                }
                this.b.add(hVar);
                Object obj2 = hVar.b;
                if (obj2 != null) {
                    fVar.put(obj2, hVar);
                }
            }
        }
    }
}
