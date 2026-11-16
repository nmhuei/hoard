package Z;

import android.os.Parcel;
import android.os.Parcelable;

/* JADX INFO: renamed from: Z.w, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0055w implements Parcelable {
    public static final Parcelable.Creator<C0055w> CREATOR = new N.h(1);
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f857h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f858i;

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeInt(this.g);
        parcel.writeInt(this.f857h);
        parcel.writeInt(this.f858i ? 1 : 0);
    }
}
