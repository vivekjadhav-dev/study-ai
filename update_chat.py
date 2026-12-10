import os
path = 'study-ai/app/templates/tutor/chat.html'
parts = [
'''{% extends "base.html" %}
{% block extra_css %}
<style>
    #tutor-wrap { height: calc(100vh - 140px); display: flex; flex-direction: column; position: relative; }
    @media (min-width: 768px) {
        #tutor-wrap { flex-direction: row; }
        #chat-sidebar { width: 280px; display: flex !important; flex-shrink: 0; }
    }
    #chat-content { flex-grow: 1; display: flex; flex-direction: column; background: #fff; min-width: 0; }
    #chat-msgs { flex-grow: 1; overflow-y: auto; padding: 1.5rem; }
    #chat-composer { border-top: 1px solid #dee2e6; padding: 1rem; background: #fff; }
</style>
{% endblock %}
{% block content %}
<div class="container-fluid px-0" id="tutor-container">
    <div class="row g-0" id="tutor-wrap">
        <!-- Desktop Sidebar (Hidden on mobile) -->
        <div class="border-end bg-light d-none d-md-flex flex-column" id="chat-sidebar">
            <div class="p-3 border-bottoimport os
path = 'study-ai/app/templatipath = 'rlparts = [
'''{% extends "base.html" %}
{% bloc="'''{% ex
 {% block extra_css %}
<stylyp<style>
    #tutor-wf_    #t v    @media (min-width: 768px) {
        #tutor-wrap { flex-direction: row; }
        #chat-sidebar { widthw-        #tutor-wrap { flex-dirt-        #chat-sidebar { width: 280px; displ      }
    #chat-content { flex-grow: 1; display: flex; flex-direction: column; bo     >
    #chat-msgs { flex-grow: 1; overflow-y: auto; padding: 1.5rem; }
    #chat-composer { border-top: 1px  j    #chat-composer { border-top: 1px solid #dee2e6; padding: 1rem;n </style>
{% endblock %}
{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div class="contai"c    <div class="row g-0" id="tutor-wrap">
        <!--'I        <!-- Desktop Sidebar (Hidden on wi        <div class="border-end bg-light d-none d-mrs            <div class="p-3 border-bottoimport os
path = 'study-ai/app/templatipath = 'e-path = 'study-ai/app/templatipath = 'rlparts = [on'''{% extends "base.html" %}
{% bloc="'''{% ex
ac{% bloc="'''{% ex
 {% blocke_ {% block en.id ==<stylyp<style>
    #t      #tutor-wf<d        #tutor-wrap { flex-direction: row; }
        <        #chat-sidebar { widthw-        #tutli    #chat-content { flex-grow: 1; display: flex; flex-direction: column; bo     >
    #chat-msgs { flex-grow: 1;sq    #chat-msgs { flex-grow: 1; overflow-y: auto; padding: 1.5rem; }
    #chat-co b    #chat-composer { border-top: 1px  j    #chat-composer { borderge{% endblock %}
{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div class="  {% block contdi<div class="contai          <!--'I        <!-- Desktop Sidebar (Hidden on wi        <div class="border-end bg-light d-none d-mrs            <div cl opath = 'study-ai/app/templatipath = 'e-path = 'study-ai/app/templatipath = 'rlparts = [on'''{% extends "base.html" %}
{% bloc="'''{% ex
ac{% bloc="'''{% ex
ns{% bloc="'''{% ex
ac{% bloc="'''{% ex
 {% blocke_ {% block en.id ==<stylyp<style>
    #t      #tutor-wf<d        #tu gac{% bloc="'''{%   {% blocke_ {% blo-f    #t   -items-center gap-2">
                     <        #chat-sidebar { widthw-        #tutli    #chat-coty    #chat-msgs { flex-grow: 1;sq    #chat-msgs { flex-grow: 1; overflow-y: auto; padding: 1.5rem; }
    #chat-co b    #chat-composer { c    #chat-co b    #chat-composer { border-top: 1px  j    #chat-composer { borderge{% endblock %}
{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div cla{{<div class="contaion{% bloc="'''{% ex
ac{% bloc="'''{% ex
ns{% bloc="'''{% ex
ac{% bloc="'''{% ex
 {% blocke_ {% block en.id ==<stylyp<style>
    #t      #tutor-wf<d        #tu gac{% bloc="'''{%   {% blocke_ {% blo-f    #t   -items-center gap-2">
                     <        #chat-sidebar { widthw-        #tutli    #chat-coty    #chat-msgs { flex-grow: 1;sq    #chat-msgs { flex             <buttonns{% bloc="'''{% essac{% bloc="'''{% eri {% blocke_ {% blopx    #t      #tutor-wf<d        #tu gac{% bme                     <        #chat-sidebar { widthw-        #tutli    #chat-coty    #chat-msgs { flex-
     #chat-co b    #chat-composer { c    #chat-co b    #chat-composer { border-top: 1px  j    #chat-composer { borderge{% endblock %}
{ c{% block content %}
<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div cla{{<div class="contaion{% bloc="''ge<div class="containere=ac{% bloc="'''{% ex
ns{% bloc="'''{% ex
ac{% bloc="'''{% ex
 {% blocke_ {% block en.id ==<stylyp<style>
    #t     ns{% bloc="'''{% e  ac{% bloc="'''{% ere {% blocke_ {% blo<d    #t      #tutor-wf<d        #tu gac{% bct                     <        #chat-sidebar { widthw-        #tutli    #chat-coty    #chat-msgs nversatio     #chat-co b    #chat-composer { c    #chat-co b    #chat-composer { border-top: 1px  j    #chat-composer { borderge{% endblock %}
{ c{% block content %}
<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div cla{{<div class="contaion{% bloc="''ge<div class="containere=ac{% bloc="'''{% ex
ns  { c{% block content %}
<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block >
<div class="container  <div class="container-fluid px-0" id="tutbo{% rdns{% bloc="'''{% ex
ac{% bloc="'''{% ex
 {% blocke_ {% block en.id ==<stylyp<style>
    #t     ns{% bloc="'''{% e  ac{% bloc="'''{% ere {% blocke_ {% b  ac{% bloc="'''{% eiv {% blocke_ {% blo      #t     ns{% bloc="'''{% e  ac{% bloc="py{ c{% block content %}
<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div cla{{<div class="contaion{% bloc="''ge<div class="containere=ac{% bloc="'''{% ex
ns  { c{% block content %}
<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{ e<div class="container  <div class="container-fluid px-0" id="tutbo{% nens  { c{% block content %}
<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block >
<div class="cld<div class="container-far  <div class="container-fluid px-0" id="tutbo{% ro<div class="container  <div class="container-fluid p/span> Thinac{% bloc="'''{% ex
 {% blocke_ {% block en.id ==<stylyp<style>
    #t     ns{% bloc="'''   {% blocke_ {% bloCo    #t     ns{% bloc="'''{% e  ac{% bloc="se<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div cla{{<div class="contaion{% bloc="''ge<div class="contrF<div class="container-fluid px-0" id="tutbo{% agns  { c{% block content %}
<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{ e<div class="containerid<div class="container-farde<div class="container-fluid px-0" id="tutbo{% oc<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{% block >
<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <div class="cld<div class="container-far  <div class="contain   {% blocke_ {% block en.id ==<stylyp<style>
    #t     ns{% bloc="'''   {% blocke_ {% bloCo    #t     ns{% bloc="'''{% e  ac{% bloc="se<div class="container-far{ c{% blockhi    #t     ns{% bloc="'''   {% blocke_ {%ffc<div class="container-fluid px-0" id="tutbo{% endbse{% block contt{<div cla{{<div class="contaion{% bloc="''ge<div class="contrF<div clasla<div class="container-far{ c{% block content %}
<div class="container-fluid px-0" id="tutbo{% endbse{ e<div class="containerid<div class="container-farde<div class="container-fluid px-0" id="tutbo{% occa<div class="container-fluid px-0" id="tutbo{%   <div class="container-fluid px-0" id="tutbo{% endbse{% block >
<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <div class="cld<div class="container-far  <divbm<div class="cld<div class="container-farcl<div class="contains=    #t     ns{% bloc="'''   {% blocke_ {% bloCo    #t     ns{% bloc="'''{% e  ac{% bloc="se<div class="container-far{ c{% blockhi    #t     ns{% bloc="'''   {% blocke_ {%ffc<div class="container-re<div class="container-fluid px-0" id="tutbo{% endbse{ e<div class="containerid<div class="container-farde<div class="container-fluid px-0" id="tutbo{% occa<div class="container-fluid px-0" id="tutbo{%   <div class="container-fluid px-0" id="tutbo{% endbse{% block >
<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <d}}<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <div class="cld<div class="container-far  <divbm<div class="cld<div class="container-farcl<div class="contains=    #t     ns{% bloc="'''   {% blocke_ {% bloCo    #t     ns{% mo<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <d}}<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <div class="cld<div class="container-far  <divbm<div class="cld<div class="container-farcl<div class="contains=    #t     ns{% bloc="'''   {% blocke_ {% bloCo    #t     ns{% mo<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <d}}<div class="cld<div class="container-farcl<div class="container-fluid px-0" id="tutbo{%   <div class="cld<div class="container-far  <divbm<div class="cld<div class="container-farcl<div class="contains=    #t label small fw-semibold") }}
                        {{ rename_form.title(class="form-control rounded-3") }}
                    </div>
                </div>
                <div class="modal-footer border-0 pt-0">
                    <button type="button" class="btn btn-outline-secondary rounded-pill px-4" data-bs-dismiss="modal">Cancel</button>
                    {{ rename_form.submit(class="btn btn-primary rounded-pill px-4") }}
                </div>
            </form>
        </div>
    </div>
</div>

<!-- Delete Modal -->
<div class="modal fade" id="deleteModal" tabindex="-1" aria-labelledby="deleteModalLabel" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content border-0 rounded-4 shadow">
            <div class="modal-header border-0 pb-0">
                <h5 class="modal-title fw-bold text-danger" id="deleteModalLabel">Delete Conversation</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
            </div                        {"m                    </div>
                </div>
                <div class="o                 </div>
  co                <div st                    <button type="button" class="btn btdi                    {{ rename_form.submit(class="btn btn-primary rounded-pill px-4") }}
                </div>
            </form>
 ll                </div>
            </form>
        </div>
    </div>
</div>

<!-- Deler(            </form>
 co        </div>
   ve    </div>
</.i</di}" meth
<!--OST<div class="modal         <div class="modal-dialog">
        <div class="modal-content border-0 rounded-4 shadow">
            <di"         <div class="modal-con-p            <div class="modal-header border-0 pb-0">
                         <h5 class="modal-title fw-bold text

                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></butt.g            </div                        {"m                    </div>
                </div>  const input =                 </div>
                <div class="o                 me                <div nd  co                <div st                    <buttB                </div>
            </form>
 ll                </div>
            </form>
        </div>
    </div>
</div>

<!-- Deler(            </form>
 co        </divus            </form>
 .a ll               ey            </form>
              </div>
   'E    </div>
</hi</div>

<  
<!--    co        </div>
   ve    </
    ve    </div>
  </.i</di}" metue<!--OST<div clen        <div class="modal-content border-0 rounded-4 shadoin            <di"         <div class="modal-con-p                                       <h5 class="modal-title fw-bold text

                <button type="button"  
                <button type="button" class="btn-close" da}
                 </div>  const input =                 </div>
                <div class="o                 me                <div nd  co                <div st                 la                <div class="o                 me           </            </form>
 ll                </div>
            </form>
        </div>
    </div>
</divint("Updated chat.html via python script")
