package O;

import G0.d;
import android.os.Parcel;
import android.os.Parcelable;

/* JADX INFO: loaded from: classes.dex */
public abstract class b implements Parcelable {
    public final Parcelable g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final a f537h = new a();
    public static final Parcelable.Creator<b> CREATOR = new d(2);

    public b() {
        this.g = null;
    }

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    @Override // android.os.Parcelable
    public void writeToParcel(Parcel parcel, int i2) {
        parcel.writeParcelable(this.g, i2);
    }

    public b(Parcelable parcelable) {
        if (parcelable != null) {
            this.g = parcelable == f537h ? null : parcelable;
            return;
        }
        throw new IllegalArgumentException("superState must not be null");
    }

    public b(Parcel parcel, ClassLoader classLoader) {
        Parcelable parcelable = parcel.readParcelable(classLoader);
        this.g = parcelable == null ? f537h : parcelable;
    }
}
