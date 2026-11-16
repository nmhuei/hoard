package androidx.fragment.app;

import android.os.Parcel;
import android.os.Parcelable;
import android.text.TextUtils;
import java.util.ArrayList;

/* JADX INFO: renamed from: androidx.fragment.app.b, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0060b implements Parcelable {
    public static final Parcelable.Creator<C0060b> CREATOR = new N.h(5);
    public final int[] g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final ArrayList f1331h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final int[] f1332i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int[] f1333j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f1334k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final String f1335l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final int f1336m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final int f1337n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final CharSequence f1338o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final int f1339p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final CharSequence f1340q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final ArrayList f1341r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final ArrayList f1342s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final boolean f1343t;

    public C0060b(C0059a c0059a) {
        int size = c0059a.f1316a.size();
        this.g = new int[size * 6];
        if (!c0059a.g) {
            throw new IllegalStateException("Not on back stack");
        }
        this.f1331h = new ArrayList(size);
        this.f1332i = new int[size];
        this.f1333j = new int[size];
        int i2 = 0;
        for (int i3 = 0; i3 < size; i3++) {
            M m2 = (M) c0059a.f1316a.get(i3);
            int i4 = i2 + 1;
            this.g[i2] = m2.f1299a;
            ArrayList arrayList = this.f1331h;
            AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = m2.b;
            arrayList.add(abstractComponentCallbacksC0075q != null ? abstractComponentCallbacksC0075q.f1406e : null);
            int[] iArr = this.g;
            iArr[i4] = m2.f1300c ? 1 : 0;
            iArr[i2 + 2] = m2.f1301d;
            iArr[i2 + 3] = m2.f1302e;
            int i5 = i2 + 5;
            iArr[i2 + 4] = m2.f;
            i2 += 6;
            iArr[i5] = m2.g;
            this.f1332i[i3] = m2.f1303h.ordinal();
            this.f1333j[i3] = m2.f1304i.ordinal();
        }
        this.f1334k = c0059a.f;
        this.f1335l = c0059a.f1320h;
        this.f1336m = c0059a.f1330r;
        this.f1337n = c0059a.f1321i;
        this.f1338o = c0059a.f1322j;
        this.f1339p = c0059a.f1323k;
        this.f1340q = c0059a.f1324l;
        this.f1341r = c0059a.f1325m;
        this.f1342s = c0059a.f1326n;
        this.f1343t = c0059a.f1327o;
    }

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeIntArray(this.g);
        parcel.writeStringList(this.f1331h);
        parcel.writeIntArray(this.f1332i);
        parcel.writeIntArray(this.f1333j);
        parcel.writeInt(this.f1334k);
        parcel.writeString(this.f1335l);
        parcel.writeInt(this.f1336m);
        parcel.writeInt(this.f1337n);
        TextUtils.writeToParcel(this.f1338o, parcel, 0);
        parcel.writeInt(this.f1339p);
        TextUtils.writeToParcel(this.f1340q, parcel, 0);
        parcel.writeStringList(this.f1341r);
        parcel.writeStringList(this.f1342s);
        parcel.writeInt(this.f1343t ? 1 : 0);
    }

    public C0060b(Parcel parcel) {
        this.g = parcel.createIntArray();
        this.f1331h = parcel.createStringArrayList();
        this.f1332i = parcel.createIntArray();
        this.f1333j = parcel.createIntArray();
        this.f1334k = parcel.readInt();
        this.f1335l = parcel.readString();
        this.f1336m = parcel.readInt();
        this.f1337n = parcel.readInt();
        Parcelable.Creator creator = TextUtils.CHAR_SEQUENCE_CREATOR;
        this.f1338o = (CharSequence) creator.createFromParcel(parcel);
        this.f1339p = parcel.readInt();
        this.f1340q = (CharSequence) creator.createFromParcel(parcel);
        this.f1341r = parcel.createStringArrayList();
        this.f1342s = parcel.createStringArrayList();
        this.f1343t = parcel.readInt() != 0;
    }
}
