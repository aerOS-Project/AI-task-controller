<template>
  <div class="sidebar-container">
    <img src="@/assets/aeros_logo.png" class="sidebar-logo" alt="logo">
    <ul class="links">
      <li class="link" v-for="route in routes" :key="route.path">
        <router-link v-if="route.meta.label" class="router-link" active-class="active" v-bind:to="route.path">{{ route.meta.label }}</router-link>
      </li>
    </ul>
    <ul class="user">
      <li class="username">
        {{user?.preferred_username}}
      </li>
      <li class="settings-dropdown">
        <div class="dropdown">
          <span class="dropbtn">{{$t('settings.settings')}}</span>
          <div class="dropdown-content">
            <a @click="changeLanguage('en')">{{$t('settings.english')}}</a>
            <a @click="changeLanguage('es')">{{$t('settings.spanish')}}</a>
          </div>
        </div>
      </li>
      <li>
        <a class="logout" @click="$emit('logout')">
          Logout <font-awesome-icon icon="arrow-right-from-bracket"></font-awesome-icon>
        </a>
      </li>
    </ul>
  </div>
</template>

<script lang="ts">
import { defineComponent ,watch} from "vue";
import router, {routes} from "@/router";
import { useI18n } from "vue-i18n";
export default defineComponent({
  name: "SideBar",
  props: ['user', 'logout'],
  setup: (props) => {
    const {locale} = useI18n()
    /**
     * Check if a role is present inside the authorized roles for a route
     * @param routeAuthorized
     * @param userRoles
     */
    const findRole = (routeAuthorized: string[], userRoles: string[]) => {
      return userRoles?.some(r => routeAuthorized.includes(r))
    }

    const changeLanguage = (lang: string) => {
      locale.value = lang;
    }
    watch(locale, () => {
      router.updateRoutes()
    })
    return {
      routes,
      changeLanguage
          /*.filter((route: any) => //TODISABLE: Uncomment to enable role based routing
              findRole(route.meta.authorized, props?.user?.realm_access?.roles
              ))*/
    }
  }
});
</script>

<style scoped>
.sidebar-container {
  height: 100vh;
  display: grid;
  grid-auto-rows: 100px auto 190px;
}

.user, .links {
  list-style: none;
  text-align: start;
  padding-inline-start: 30px;
}

li, li > a {
  color: #004AAD
}

.link {
  padding: 0.2em;
}

.link, router-link, .logout {
  user-select: none;
}

.router-link {
  text-decoration: none;
}

.user > li {
  padding-top: 25px;
}

.logout {
  text-decoration: none;
  display: flex;
  cursor: pointer;
  justify-content: space-between;
  align-items: center;
  padding-right: 20px;
}

.active {
  font-weight: bold;
}

.username {
  text-transform: capitalize;
  font-weight: bold;
  font-size: 14px;
}

.sidebar-logo {
  margin-top: 34px;
  justify-self: center;
}

.settings-dropdown .dropdown {
  position: relative;
  display: inline-block;
}

.settings-dropdown .dropbtn {
  color: #004AAD;
  font-size: 16px;
  cursor: pointer;
}

.settings-dropdown .dropdown-content {
  display: none;
  position: absolute;
  background-color: #f9f9f9;
  min-width: 160px;
  box-shadow: 0px 8px 16px 0px rgba(0,0,0,0.2);
  z-index: 1;
}

.settings-dropdown .dropdown-content a {
  color: black;
  padding: 12px 16px;
  text-decoration: none;
  display: block;
}

.settings-dropdown .dropdown-content a:hover {
  background-color: #f1f1f1;
  cursor: pointer; 
}

.settings-dropdown .dropdown:hover .dropdown-content {
  display: block;
}
</style>