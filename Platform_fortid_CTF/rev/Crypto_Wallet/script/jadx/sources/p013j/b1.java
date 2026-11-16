package p013j;

import G0.d;
import O.b;
import android.os.Parcel;
import android.os.Parcelable;

/* JADX INFO: loaded from: classes.dex */
public final class b1 extends b {
    public static final Parcelable.Creator<b1> CREATOR = new d(4);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2695i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f2696j;

    public b1(Parcel parcel, ClassLoader classLoader) {
        super(parcel, classLoader);
        this.f2695i = parcel.readInt();
        this.f2696j = parcel.readInt() != 0;
    }

    @Override // O.b, android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        super.writeToParcel(parcel, i2);
        parcel.writeInt(this.f2695i);
        parcel.writeInt(this.f2696j ? 1 : 0);
    }
}
