package p034u;

import java.util.ArrayList;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public class f implements d {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final m f3217d;
    public int f;
    public int g;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public m f3215a = null;
    public boolean b = false;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f3216c = false;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f3218e = 1;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f3219h = 1;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public g f3220i = null;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f3221j = false;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final ArrayList f3222k = new ArrayList();

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final ArrayList f3223l = new ArrayList();

    public f(m mVar) {
        this.f3217d = mVar;
    }

    @Override // p034u.d
    public final void a(d dVar) {
        ArrayList<f> arrayList = this.f3223l;
        Iterator it = arrayList.iterator();
        while (it.hasNext()) {
            if (!((f) it.next()).f3221j) {
                return;
            }
        }
        this.f3216c = true;
        m mVar = this.f3215a;
        if (mVar != null) {
            mVar.a(this);
        }
        if (this.b) {
            this.f3217d.a(this);
            return;
        }
        f fVar = null;
        int i2 = 0;
        for (f fVar2 : arrayList) {
            if (!(fVar2 instanceof g)) {
                i2++;
                fVar = fVar2;
            }
        }
        if (fVar != null && i2 == 1 && fVar.f3221j) {
            g gVar = this.f3220i;
            if (gVar != null) {
                if (!gVar.f3221j) {
                    return;
                } else {
                    this.f = this.f3219h * gVar.g;
                }
            }
            d(fVar.g + this.f);
        }
        m mVar2 = this.f3215a;
        if (mVar2 != null) {
            mVar2.a(this);
        }
    }

    public final void b(m mVar) {
        this.f3222k.add(mVar);
        if (this.f3221j) {
            mVar.a(mVar);
        }
    }

    public final void c() {
        this.f3223l.clear();
        this.f3222k.clear();
        this.f3221j = false;
        this.g = 0;
        this.f3216c = false;
        this.b = false;
    }

    public void d(int i2) {
        if (this.f3221j) {
            return;
        }
        this.f3221j = true;
        this.g = i2;
        for (d dVar : this.f3222k) {
            dVar.a(dVar);
        }
    }

    public final String toString() {
        String str;
        StringBuilder sb = new StringBuilder();
        sb.append(this.f3217d.b.f3079W);
        sb.append(":");
        switch (this.f3218e) {
            case 1:
                str = "UNKNOWN";
                break;
            case 2:
                str = "HORIZONTAL_DIMENSION";
                break;
            case 3:
                str = "VERTICAL_DIMENSION";
                break;
            case 4:
                str = "LEFT";
                break;
            case 5:
                str = "RIGHT";
                break;
            case 6:
                str = "TOP";
                break;
            case 7:
                str = "BOTTOM";
                break;
            case 8:
                str = "BASELINE";
                break;
            default:
                str = "null";
                break;
        }
        sb.append(str);
        sb.append("(");
        sb.append(this.f3221j ? Integer.valueOf(this.g) : "unresolved");
        sb.append(") <t=");
        sb.append(this.f3223l.size());
        sb.append(":d=");
        sb.append(this.f3222k.size());
        sb.append(">");
        return sb.toString();
    }
}
