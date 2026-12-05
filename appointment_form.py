"""Home page appointment form (Dr 5 Dec 2026). Opens WhatsApp with the answers typed out;
the logic is in assets/wa-form.js (same file on all three clinic sites)."""

APPOINTMENT_FORM = """<!-- appointment-form: opens WhatsApp with the answers typed out (wa-form.js) -->
<section class="wa-book" id="appointment"><div class="wrap wa-book-grid">
  <div>
    <div class="eyebrow">Book an appointment</div>
    <h2>Book an appointment on WhatsApp</h2>
    <p class="wa-book-note">Fill in four quick details and WhatsApp opens with your message ready to send to the clinic. Tell us your area so we can suggest a time that suits your trip to Rajouri Garden.</p>
    <p class="wa-book-note">Prefer to talk? Call <a href="tel:+918744985976">+91 87449 85976</a>, every day 10 am to 7 pm.</p>
  </div>
  <form class="wa-form" data-wa-form data-site="sobtidentalcare.com" novalidate aria-label="Book an appointment on WhatsApp">
    <label>Your name<input name="name" data-line="Name" required autocomplete="name"></label>
    <label>Your area<input name="area" data-line="I live in" required list="wa-areas" autocomplete="address-level2" placeholder="e.g. Rajouri Garden"></label>
    <datalist id="wa-areas"><option value="Rajouri Garden"><option value="Tagore Garden"><option value="Subhash Nagar"><option value="Ramesh Nagar"><option value="Kirti Nagar"><option value="Moti Nagar"><option value="Punjabi Bagh"><option value="Paschim Vihar"><option value="Hari Nagar"><option value="Tilak Nagar"><option value="Janakpuri"><option value="Vikaspuri"><option value="Patel Nagar"><option value="Rajinder Nagar"><option value="Naraina"><option value="Uttam Nagar"><option value="Dwarka"></datalist>
    <label>What do you need?<select name="treatment" data-line="For" required><option value="">Choose one</option><option>Check-up</option><option>Tooth pain or swelling</option><option>Root canal</option><option>Filling</option><option>Cleaning</option><option>Tooth removal</option><option>Children's teeth</option><option>Braces or aligners</option><option>Dental implants</option><option>Smile design, veneers or whitening</option><option>Something else</option></select></label>
    <label><b>Preferred day <span>(optional)</span></b><select name="day" data-line="Preferred day"><option value="">Choose a day</option><option>Today</option><option>Tomorrow</option><option>This week</option><option>Saturday or Sunday</option><option>Any day</option></select></label>
    <p class="wa-form-error" role="alert"></p>
    <button type="submit"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C9.08 3 3.43 8.64 3.43 15.6c0 2.22.58 4.39 1.69 6.3L3.33 28.5l6.78-1.78a12.55 12.55 0 0 0 5.93 1.5h.01c6.95 0 12.6-5.65 12.6-12.6 0-3.37-1.31-6.53-3.69-8.91A12.5 12.5 0 0 0 16.04 3Zm0 23.09h-.01a10.47 10.47 0 0 1-5.34-1.46l-.38-.23-4.02 1.06 1.07-3.92-.25-.4a10.43 10.43 0 0 1-1.6-5.55c0-5.78 4.71-10.48 10.5-10.48 2.8 0 5.43 1.09 7.41 3.07a10.42 10.42 0 0 1 3.07 7.42c0 5.78-4.71 10.49-10.45 10.49Zm5.75-7.85c-.31-.16-1.86-.92-2.15-1.02-.29-.11-.5-.16-.71.16-.21.31-.81 1.02-1 1.23-.18.21-.37.24-.68.08-.31-.16-1.33-.49-2.53-1.56-.93-.83-1.56-1.86-1.75-2.17-.18-.31-.02-.48.14-.64.14-.14.31-.37.47-.55.16-.18.21-.31.31-.52.1-.21.05-.39-.03-.55-.08-.16-.71-1.71-.97-2.34-.26-.61-.52-.53-.71-.54h-.6c-.21 0-.55.08-.84.39-.29.31-1.1 1.07-1.1 2.62 0 1.55 1.13 3.04 1.28 3.25.16.21 2.22 3.38 5.37 4.74.75.32 1.34.52 1.8.66.75.24 1.44.21 1.98.13.6-.09 1.86-.76 2.12-1.5.26-.73.26-1.36.18-1.5-.08-.13-.29-.21-.6-.37Z"/></svg>Send on WhatsApp</button>
    <p class="wa-form-small">This opens WhatsApp with your message ready, so you just press Send. Nothing is saved on this website. The clinic replies to confirm a time.</p>
  </form>
</div></section>
"""
