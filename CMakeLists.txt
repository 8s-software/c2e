cmake_minimum_required(VERSION 2.8.12)

project(c2e)

if(${CMAKE_SOURCE_DIR} EQUAL ${CMAKE_BINARY_DIR})
	message(FATAL_ERROR "IN_SOURCE build is not support!!!")
endif()

if(EXISTS ${CMAKE_SOURCE_DIR}/description.txt)
	file(STRINGS
		${CMAKE_SOURCE_DIR}/description.txt
		C2E_VERSION
		REGEX [0-9]+\\.[0-9]+\\.[0-9]+
	)
	string(REGEX MATCH [0-9]+\\.[0-9]+\\.[0-9]+ C2E_VERSION "${C2E_VERSION}")
endif(EXISTS ${CMAKE_SOURCE_DIR}/description.txt)

include(GNUInstallDirs)
include(FindPkgConfig)

pkg_check_modules(BASHCOMP bash-completion)

if(BASHCOMP_FOUND)
	execute_process(
		COMMAND ${PKG_CONFIG_EXECUTABLE} bash-completion --variable=completionsdir
		OUTPUT_VARIABLE COMPLETIONS_DIR
		OUTPUT_STRIP_TRAILING_WHITESPACE
	)
endif(BASHCOMP_FOUND)

if(NOT DEFINED COMPLETIONS_DIR)
	set(COMPLETIONS_DIR "/etc/bash_completion.d")
endif(NOT DEFINED COMPLETIONS_DIR)


file(READ ${CMAKE_SOURCE_DIR}/scripts/c2e C2E_BODY_IN)
string(REPLACE "@VERSION@" "${C2E_VERSION}" C2E_BODY_OUT "${C2E_BODY_IN}")
file(WRITE ${CMAKE_BINARY_DIR}/scripts/c2e "${C2E_BODY_OUT}")

file(GLOB C2E_SCRIPTS ${CMAKE_BINARY_DIR}/scripts/*)
file(GLOB C2E_COMPLETIONS ${CMAKE_SOURCE_DIR}/bash-completion/*)

install(PROGRAMS
	${C2E_SCRIPTS}
	DESTINATION ${CMAKE_INSTALL_BINDIR}
)

install(FILES
	${C2E_COMPLETIONS}
	DESTINATION ${COMPLETIONS_DIR}
)

message(STATUS "Install scripts to ${CMAKE_INSTALL_FULL_BINDIR}")
message(STATUS "Install completions to ${COMPLETIONS_DIR}")
