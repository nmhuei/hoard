package p008f0;

import android.os.Parcel;
import android.util.SparseIntArray;
import p023o.f;

/* JADX INFO: loaded from: classes.dex */
public final class b extends a {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final SparseIntArray f2313d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final Parcel f2314e;
    public final int f;
    public final int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final String f2315h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2316i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f2317j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f2318k;

    public b(Parcel parcel) {
        this(parcel, parcel.dataPosition(), parcel.dataSize(), "", new f(0), new f(0), new f(0));
    }

    @Override // p008f0.a
    public final b a() {
        Parcel parcel = this.f2314e;
        int iDataPosition = parcel.dataPosition();
        int i2 = this.f2317j;
        if (i2 == this.f) {
            i2 = this.g;
        }
        return new b(parcel, iDataPosition, i2, this.f2315h + "  ", this.f2311a, this.b, this.f2312c);
    }

    @Override // p008f0.a
    public final boolean e(int i2) {
        while (this.f2317j < this.g) {
            int i3 = this.f2318k;
            if (i3 == i2) {
                return true;
            }
            if (String.valueOf(i3).compareTo(String.valueOf(i2)) > 0) {
                return false;
            }
            int i4 = this.f2317j;
            Parcel parcel = this.f2314e;
            parcel.setDataPosition(i4);
            int i5 = parcel.readInt();
            this.f2318k = parcel.readInt();
            this.f2317j += i5;
        }
        return this.f2318k == i2;
    }

    @Override // p008f0.a
    public final void h(int i2) {
        int i3 = this.f2316i;
        SparseIntArray sparseIntArray = this.f2313d;
        Parcel parcel = this.f2314e;
        if (i3 >= 0) {
            int i4 = sparseIntArray.get(i3);
            int iDataPosition = parcel.dataPosition();
            parcel.setDataPosition(i4);
            parcel.writeInt(iDataPosition - i4);
            parcel.setDataPosition(iDataPosition);
        }
        this.f2316i = i2;
        sparseIntArray.put(i2, parcel.dataPosition());
        parcel.writeInt(0);
        parcel.writeInt(i2);
    }

    public b(Parcel parcel, int i2, int i3, String str, f fVar, f fVar2, f fVar3) {
        super(fVar, fVar2, fVar3);
        this.f2313d = new SparseIntArray();
        this.f2316i = -1;
        this.f2318k = -1;
        this.f2314e = parcel;
        this.f = i2;
        this.g = i3;
        this.f2317j = i2;
        this.f2315h = str;
    }
}
